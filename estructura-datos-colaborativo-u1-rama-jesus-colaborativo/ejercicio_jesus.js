// --- ARREGLOS ---
let arreglo = Array.from({length: 10}, () => Math.floor(Math.random() * 100));
console.log("Arreglo original:", arreglo);

let modificado = arreglo.map((num, i) => {
    if (num % 2 !== 0) return 0; // Impares a cero
    return num * i;              // Pares por su índice
});
console.log("Arreglo modificado:", modificado);

// --- MATRICES ---
let matriz = [[1, 2, 3], [4, 5, 6], [7, 8, 9]];
console.log("Matriz original:", matriz);

// Sumar elementos
let suma = matriz.flat().reduce((a, b) => a + b, 0);
console.log("Suma total:", suma);

// Intercambiar filas
[matriz[0], matriz[2]] = [matriz[2], matriz[0]];
console.log("Matriz intercambiada:", matriz);