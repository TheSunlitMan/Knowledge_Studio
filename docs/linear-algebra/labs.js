'use strict';

(() => {
  const math = linearAlgebra;
  const colors = { purple: '#bdadff', mint: '#6be4ce', peach: '#ffb497', gray: '#aab8d3' };
  const vector = values => '(' + values.map(value => String(value).replace('-', '−')).join(', ') + ')';
  const number = (label, value, min = -4, max = 4) =>
    `<label>${label}<input type="number" step="1" min="${min}" max="${max}" value="${value}" required></label>`;
  const select = (label, options) =>
    `<label>${label}<select>${options.map(([value, name]) => `<option value="${value}">${name}</option>`).join('')}</select></label>`;
  const plot = label => `<canvas class="plot" width="540" height="270" role="img" aria-label="${label}"></canvas>`;
  const matrix = (values, labels = ['a₁₁', 'a₁₂', 'a₂₁', 'a₂₂']) =>
    values.map((value, i) => number(labels[i], value)).join('');

  function mount(name, controls, render, content = '', visible = () => true) {
    const host = document.querySelector(`[data-lab="${name}"]`);
    host.innerHTML = `<div class="controls">${controls}</div>${content}<output aria-live="polite"></output>`;
    const fields = [...host.querySelectorAll('input,select')];
    const output = host.querySelector('output');
    function update() {
      const values = fields.map(field => field.type === 'number' ? field.valueAsNumber : field.value);
      fields.forEach((field, i) => { field.closest('label').hidden = !visible(i, values); });
      const invalid = fields.find(field => !field.closest('label').hidden && !field.validity.valid);
      if (invalid) {
        output.textContent = `Введите целое число от ${invalid.min} до ${invalid.max}.`;
        return;
      }
      render(values, output, host);
    }
    host.addEventListener('input', update);
    update();
  }

  function painter(canvas, extent = 6) {
    const ctx = canvas.getContext('2d');
    const { width, height } = canvas;
    const unit = (height / 2 - 12) / extent;
    const pixel = ([x, y]) => [width / 2 + x * unit, height / 2 - y * unit];
    const drawLine = (from, to, hue, weight = 1) => {
      ctx.beginPath();
      ctx.strokeStyle = hue;
      ctx.lineWidth = weight;
      ctx.moveTo(...pixel(from));
      ctx.lineTo(...pixel(to));
      ctx.stroke();
    };
    ctx.clearRect(0, 0, width, height);
    const horizontal = Math.ceil(width / (2 * unit));
    for (let x = -horizontal; x <= horizontal; x++) drawLine([x, -extent - 1], [x, extent + 1], '#263247');
    for (let y = -extent - 1; y <= extent + 1; y++) drawLine([-horizontal, y], [horizontal, y], '#263247');
    drawLine([-horizontal, 0], [horizontal, 0], '#5e6b83');
    drawLine([0, -extent - 1], [0, extent + 1], '#5e6b83');

    function dot(point, hue, radius = 3) {
      ctx.beginPath();
      ctx.fillStyle = hue;
      ctx.arc(...pixel(point), radius, 0, 2 * Math.PI);
      ctx.fill();
    }
    function arrow(to, hue, label, from = [0, 0]) {
      const [x, y] = pixel(to);
      const [sx, sy] = pixel(from);
      if (x === sx && y === sy) {
        dot(to, hue, 4);
      } else {
        drawLine(from, to, hue, 2.5);
        const angle = Math.atan2(y - sy, x - sx);
        ctx.beginPath();
        ctx.fillStyle = hue;
        ctx.moveTo(x, y);
        ctx.lineTo(x - 11 * Math.cos(angle - .45), y - 11 * Math.sin(angle - .45));
        ctx.lineTo(x - 11 * Math.cos(angle + .45), y - 11 * Math.sin(angle + .45));
        ctx.fill();
      }
      if (!label) return;
      ctx.fillStyle = hue;
      ctx.font = '600 14px system-ui';
      ctx.fillText(label, x + 6, y - 6);
    }
    return { drawLine, arrow, dot };
  }

  function transformPlot(canvas, A) {
    const extent = Math.max(4, Math.max(...A.map(Math.abs)) * 4);
    const view = painter(canvas, extent);
    for (let i = -2; i <= 2; i++) {
      view.drawLine(math.apply(A, [i, -2]), math.apply(A, [i, 2]), '#8675c7', 1.5);
      view.drawLine(math.apply(A, [-2, i]), math.apply(A, [2, i]), '#8675c7', 1.5);
    }
    view.arrow(math.apply(A, [1, 0]), colors.mint, 'T(e₁)');
    view.arrow(math.apply(A, [0, 1]), colors.peach, 'T(e₂)');
  }

  function table(rows, caption, heading = false, selected = []) {
    const cell = (value, row, col) => {
      const tag = heading && (row === 0 || col === 0) ? 'th' : 'td';
      const scope = tag === 'th' ? ` scope="${row === 0 ? 'col' : 'row'}"` : '';
      const highlight = row === selected[0] && col === selected[1] ? ' class="selected-cell"' : '';
      return `<${tag}${scope}${highlight}>${value}</${tag}>`;
    };
    return `<table aria-label="${caption}"><tbody>${rows.map((row, i) =>
      `<tr>${row.map((value, j) => cell(value, i, j)).join('')}</tr>`).join('')}</tbody></table>`;
  }

  function operationTable(p, operation, symbol, a, b) {
    const indexes = Array.from({ length: p }, (_, i) => i);
    const rows = [[symbol, ...indexes], ...indexes.map(i => [i, ...indexes.map(j => math.mod(operation(i, j), p))])];
    return table(rows, symbol === '+' ? 'Таблица сложения' : 'Таблица умножения', true, [a + 1, b + 1]);
  }

  const finiteFields = [2, 3, 5, 7].map(p => [p, `𝔽${'₀₁₂₃₄₅₆₇₈₉'[p]}`]);
  mount('field', select('Поле или кольцо', [...finiteFields, [6, 'ℤ/6ℤ'], ['Q', 'ℚ'], ['R', 'ℝ'], ['C', 'ℂ']])
    + number('a', 3, -12, 12) + number('b', 4, -12, 12), ([field, a, b], output, host) => {
    const tables = host.querySelector('.table-scroll');
    const canvas = host.querySelector('canvas');
    const p = Number(field);
    tables.hidden = !p;
    canvas.hidden = !['R', 'C'].includes(field);
    if (p) {
      const x = math.mod(a, p), y = math.mod(b, p);
      const inv = math.inverse(x, p);
      tables.innerHTML = operationTable(p, (i, j) => i + j, '+', x, y)
        + operationTable(p, (i, j) => i * j, '×', x, y);
      const allInvertible = Array.from({length: p - 1}, (_, i) => i + 1)
        .every(n => math.inverse(n, p) !== null);
      output.textContent = `a ≡ ${x}, b ≡ ${y}. a + b ≡ ${math.mod(x + y, p)}, ab ≡ ${math.mod(x * y, p)}, −a ≡ ${math.mod(-x, p)}. `
        + (inv === null ? 'У a нет обратного.' : `Обратный к a: ${inv}.`)
        + (allInvertible ? ` У всех ненулевых остатков есть обратные. Характеристика ${p}.`
          : ' Есть ненулевые остатки без обратного. В ℤ/6ℤ 2·3 ≡ 0.');
    } else if (field === 'C') {
      painter(canvas, Math.max(6, Math.abs(a) + 1, Math.abs(b) + 1)).arrow([a, b], colors.mint, 'z');
      const denominator = a * a + b * b;
      output.textContent = `z = (${a}) + (${b})i, |z|² = ${denominator}. `
        + (denominator ? `1/z = ${math.format(math.fraction(a, denominator))} + (${math.format(math.fraction(-b, denominator))})i.` : 'У 0 нет обратного.');
    } else {
      if (field === 'R') {
        const view = painter(canvas, Math.max(6, Math.abs(a) + 1, Math.abs(b) + 1));
        view.dot([a, 0], colors.mint, 5);
        view.dot([b, 0], colors.peach, 3);
      }
      output.textContent = `a + b = ${a + b}, ab = ${a * b}. `
        + (b ? `a/b = ${math.format(math.fraction(a, b))}.` : 'На ноль делить нельзя.');
    }
  }, '<div class="table-scroll"></div>' + plot('Числовая ось или комплексная плоскость'));

  mount('dimension', select('Пространство', [['R', 'ℂ над ℝ'], ['C', 'ℂ над ℂ'], ...finiteFields.map(([p, label]) => [p, `${label}ⁿ над ${label}`])])
    + number('Re z', 2) + number('Im z', -1) + number('Размерность n', 3, 0, 8),
  ([field, a, b, n], output) => {
    const p = Number(field);
    if (p) output.textContent = `Базис состоит из ${n} стандартных векторов. Каждый коэффициент имеет ${p} вариантов, поэтому всего ${p}^${n} = ${p ** n} векторов.`;
    else if (field === 'R') output.textContent = `Базис (1, i). Координаты z: ${vector([a, b])}. dimℝ ℂ = 2.`;
    else output.textContent = `Базис (1). Единственная координата z: (${a}) + (${b})i. dimℂ ℂ = 1.`;
  }, '', (i, [field]) => i === 0 || (Number(field) ? i === 3 : i < 3));

  mount('space', select('Векторы', [['pair', 'Пары чисел'], ['poly', 'Многочлены P₁(ℝ)'], ['diag', 'Диагональные матрицы']])
    + number('u₁', 2) + number('u₂', -1) + number('v₁', 1) + number('v₂', 3) + number('α', 2),
  ([kind, a, b, c, d, scalar], output) => {
    const show = ([x, y]) => ({ pair: vector([x, y]), poly: `(${x}) + (${y})t`, diag: `diag${vector([x, y])}` })[kind];
    const u = [a, b], v = [c, d];
    const sum = math.add(u, v);
    const left = math.scale(scalar, sum);
    const right = math.add(math.scale(scalar, u), math.scale(scalar, v));
    output.textContent = `Ноль: ${show([0, 0])}. u + v = ${show(sum)}. α(u + v) = ${show(left)}, αu + αv = ${show(right)}.`;
  });

  mount('subspace', number('Сдвиг c', 1, -3, 3), ([c], output, host) => {
    const view = painter(host.querySelector('canvas'), 8);
    view.drawLine([-10, -10 + c], [10, 10 + c], colors.purple, 2);
    view.dot([0, 0], colors.gray, 4);
    view.arrow([1, 1 + c], colors.mint, 'u');
    view.arrow([2, 2 + c], colors.peach, 'v');
    view.arrow([3, 3 + 2 * c], colors.gray, 'u+v');
    output.textContent = c === 0 ? 'Прямая y=x содержит ноль и состоит из всех кратных (1,1). Это подпространство.'
      : `Ноль лежит вне прямой. u + v = ${vector([3, 3 + 2 * c])}, хотя при x=3 на прямой y=${3 + c}.`;
  }, plot('Прямая и сумма двух её точек'));

  mount('combination', number('a', 2, -3, 3) + number('b', -1, -3, 3), ([a, b], output, host) => {
    const first = math.scale(a, [2, 1]), second = math.scale(b, [-1, 2]);
    const sum = math.add(first, second);
    const view = painter(host.querySelector('canvas'), 11);
    view.arrow(first, colors.mint, 'av₁');
    view.arrow(sum, colors.peach, 'bv₂', first);
    view.arrow(sum, colors.purple);
    output.textContent = `v₁ = (2, 1), v₂ = (−1, 2). ${vector(first)} + ${vector(second)} = ${vector(sum)}.`;
  }, plot('Сложение векторов по правилу треугольника'));

  mount('span', number('v₂,x', 2, -3, 3) + number('v₂,y', 1, -3, 3), ([x, y], output, host) => {
    const view = painter(host.querySelector('canvas'), 10);
    const rank = math.rank2([2, x, 1, y]);
    if (rank === 1) view.drawLine([-22, -11], [22, 11], '#8675c7', 2);
    for (let a = -2; a <= 2; a++) {
      for (let b = -2; b <= 2; b++) view.dot([2 * a + b * x, a + b * y], colors.purple);
    }
    view.arrow([2, 1], colors.mint, 'v₁');
    view.arrow([x, y], colors.peach, 'v₂');
    output.textContent = rank === 1 ? 'v₁=(2,1). Оболочка — прямая, размерность 1.'
      : 'v₁=(2,1). Оболочка — вся ℝ², размерность 2.';
  }, plot('Линейные комбинации двух векторов'));

  mount('independence', select('Поле', [[0, 'ℝ'], ...finiteFields]) + matrix([1, 4, 2, -1]), ([p, ...A], output) => {
    const rank = math.rank2(A, Number(p));
    const det = math.determinant(A);
    output.textContent = `Определитель: ${p === '0' ? det : `${det} ≡ ${math.mod(det, Number(p))} (mod ${p})`}. Ранг: ${rank}. `
      + (rank === 2 ? 'Два столбца линейно независимы.' : 'Столбцы линейно зависимы, поэтому Ax=0 имеет ненулевое решение.');
  });

  mount('basis', matrix([2, 1, 1, 2], ['b₁,x', 'b₂,x', 'b₁,y', 'b₂,y']) + number('vₓ', 2) + number('vᵧ', 3),
  ([a, b, c, d, x, y], output, host) => {
    const det = math.determinant([a, b, c, d]);
    const view = painter(host.querySelector('canvas'));
    view.arrow([a, c], colors.mint, 'b₁');
    view.arrow([b, d], colors.peach, 'b₂');
    view.arrow([x, y], colors.purple, 'v');
    if (!det) {
      output.textContent = 'Столбцы зависимы, поэтому они не образуют базис ℝ².';
      return;
    }
    const first = math.format(math.fraction(d * x - b * y, det));
    const second = math.format(math.fraction(a * y - c * x, det));
    output.textContent = `В стандартном базисе v = ${vector([x, y])}. В базисе B координаты ${vector([first, second])}.`;
  }, plot('Новый базис и фиксированный вектор'));

  function initElimination() {
    const changeSize = select('Число неизвестных', [[2, '2'], [3, '3']]);
    const columns = [1, -3, 0, 2, 2, -6, 1, 4].map((value, i) =>
      number(['a₁₁', 'a₁₂', 'a₁₃', 'b₁', 'a₂₁', 'a₂₂', 'a₂₃', 'b₂'][i], value, -9, 9));
    let result, index = 0;
    function display(host, output) {
      const current = result.steps[index];
      host.querySelector('.table-scroll').innerHTML = table(current.rows, 'Расширенная матрица');
      const [prev, next] = host.querySelectorAll('button');
      prev.disabled = index === 0;
      next.disabled = index === result.steps.length - 1;
      const free = result.variables - result.pivots.length;
      let report = `Шаг ${index} из ${result.steps.length - 1}. ${current.label}.`;
      if (next.disabled) {
        report += result.inconsistent ? ' Противоречивая строка. Решений нет.'
          : free ? ` Свободных переменных: ${free}. Бесконечно много решений.` : ' Единственное решение записано в правом столбце.';
      }
      output.textContent = report;
    }

    mount('systems', changeSize + columns.join(''), ([size, ...values], output, host) => {
      const three = size === '3';
      const [a, b, c, x, d, e, f, y] = values;
      result = math.eliminate(three ? [[a, b, c, x], [d, e, f, y]] : [[a, b, x], [d, e, y]]);
      index = 0;
      display(host, output);
    }, '<div class="table-scroll"></div><div class="controls"><button type="button">Назад</button><button type="button">Следующий шаг</button></div>', (i, [size]) => size === '3' || (i !== 3 && i !== 7));
    const host = document.querySelector('[data-lab="systems"]');
    [...host.querySelectorAll('button')].forEach((button, i) => {
      button.addEventListener('click', () => {
        if ([...host.querySelectorAll('input')].some(field => !field.closest('label').hidden && !field.validity.valid)) return;
        index += i === 0 ? -1 : 1;
        display(host, host.querySelector('output'));
      });
    });
  }
  initElimination();

  mount('map', matrix([2, 1, 0, 1]), (A, output, host) => {
    const rank = math.rank2(A);
    transformPlot(host.querySelector('canvas'), A);
    const [a, b, c, d] = A;
    const kernel = ['ℝ²', `span${vector(a || b ? [-b, a] : [-d, c])}`, '{0}'][rank];
    const image = ['{0}', `span${vector(a || c ? [a, c] : [b, d])}`, 'ℝ²'][rank];
    output.textContent = `T(e₁)=${vector([a, c])}, T(e₂)=${vector([b, d])}. ker T = ${kernel}, im T = ${image}. `
      + `dim ker T + dim im T = ${2 - rank} + ${rank} = 2.`;
  }, plot('Образ координатной сетки под действием матрицы'));

  mount('proof', select('Следующий шаг', [['', 'Выберите шаг'], ['sum', 'Сложить представления'], ['diff', 'Вычесть представления'], ['swap', 'Поменять два вектора местами']]),
    ([choice], output) => {
      output.textContent = {
        '': '∑aᵢvᵢ = ∑bᵢvᵢ.',
        diff: '∑(aᵢ − bᵢ)vᵢ = 0. По независимости каждый aᵢ − bᵢ = 0, значит коэффициенты совпадают.',
        sum: 'Сумма двух представлений даёт удвоенный вектор. Чтобы применить определение независимости, справа нужен ноль.',
        swap: 'Перестановка сохраняет независимость, но равенство коэффициентов всё ещё требуется вывести.'
      }[choice];
    });

  transformPlot(document.querySelector('#hero-plot'), [1, 1, -1, 2]);
})();
