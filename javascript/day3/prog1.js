let arr = [1, 2, 3, 4, 5];

// General for loop for array
for (let i = 0; i < arr.length; i++) {
  console.log(`${arr[i]} power 2 is: ${arr[i] ** 2}`);
}

// for...of loop for array
for (let item of arr) {
  console.log(`${item} power 3 is: ${item ** 3}`);
}

//for in loop for array
for (let idx in arr) {
    console.log(`${arr[idx]} power 4 is ${arr[idx] ** 4}`);
}