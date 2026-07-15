let arr = ["apple", "Banana", "apple", "mango", "apple"];

//searching a value in arr using indexof : from left
//syntax => indexof(value,start_index)
let res1 = arr.indexOf("apple");
console.log(res1);

//searching a value in arr using lastindexOf : from right
let res2 = arr.lastIndexOf("apple");
console.log(res2);
arr[2] = "goa";
console.log(arr);