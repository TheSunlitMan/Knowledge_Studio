'use strict';

const linearAlgebra = (() => {
  const mod = (n, p) => ((n % p) + p) % p;
  const determinant = ([a, b, c, d]) => a * d - b * c;
  const apply = ([a, b, c, d], [x, y]) => [a * x + b * y, c * x + d * y];
  const add = ([x, y], [a, b]) => [x + a, y + b];
  const scale = (n, [x, y]) => [n * x, n * y];

  function inverse(n, p) {
    for (let k = 1; k < p; k++) {
      if (mod(n * k, p) === 1) return k;
    }
    return null;
  }

  function rank2(matrix, modulus = 0) {
    const zero = modulus ? n => mod(n, modulus) === 0 : n => n === 0;
    if (matrix.every(zero)) return 0;
    return zero(determinant(matrix)) ? 1 : 2;
  }

  function gcd(a, b) {
    while (b !== 0) [a, b] = [b, a % b];
    return Math.abs(a);
  }

  function fraction(n, d = 1) {
    if (!d) throw new RangeError('Знаменатель равен нулю');
    const divisor = gcd(n, d) * Math.sign(d);
    return { n: n / divisor, d: d / divisor };
  }

  const divide = (a, b) => fraction(a.n * b.d, a.d * b.n);
  const multiply = (a, b) => fraction(a.n * b.n, a.d * b.d);
  const subtract = (a, b) => fraction(a.n * b.d - b.n * a.d, a.d * b.d);
  const format = ({n, d}) => d === 1 ? String(n) : `${n}/${d}`;

  // The lab bounds entries to integers in [-9, 9] and uses at most two rows.
  function eliminate(augmented) {
    const rows = augmented.map(row => row.map(n => fraction(n)));
    const variables = rows[0].length - 1;
    const steps = [];
    const pivots = [];
    const record = label => steps.push({ label, rows: rows.map(row => row.map(format)) });
    record('Исходная расширенная матрица');
    for (let col = 0; col < variables && pivots.length < rows.length; col++) {
      const row = pivots.length;
      const pivot = rows.findIndex((values, index) => index >= row && values[col].n !== 0);
      if (pivot < 0) continue;
      if (pivot !== row) {
        [rows[row], rows[pivot]] = [rows[pivot], rows[row]];
        record(`R${row + 1} ↔ R${pivot + 1}`);
      }
      const coefficient = rows[row][col];
      if (coefficient.n !== 1 || coefficient.d !== 1) {
        rows[row] = rows[row].map(entry => divide(entry, coefficient));
        record(`R${row + 1} ← R${row + 1} / (${format(coefficient)})`);
      }
      for (let i = 0; i < rows.length; i++) {
        if (i === row || rows[i][col].n === 0) continue;
        const factor = rows[i][col];
        rows[i] = rows[i].map((entry, j) => subtract(entry, multiply(factor, rows[row][j])));
        record(`R${i + 1} ← R${i + 1} − (${format(factor)}) R${row + 1}`);
      }
      pivots.push(col);
    }
    const inconsistent = rows.some(row => row.slice(0, variables).every(entry => entry.n === 0) && row[variables].n !== 0);
    return { steps, pivots, inconsistent, variables };
  }

  return { mod, determinant, apply, add, scale, inverse, rank2, fraction, format, eliminate };
})();

if (typeof module !== 'undefined') module.exports = linearAlgebra;
