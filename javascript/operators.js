//Arthemetic operators:
let name = "srilakshmi";
console.log("Arthematic Operators");
console.log("Addition", 10 + 20);
console.log("Subtraction", 10 - 20);
console.log("Multiplication", 10 * 20);
console.log("Dividion", 10 / 20);
console.log("modulo", 10 % 20);
console.log("Power", 10 ** 2);
console.log("My name is ${name}");

//assignment operators:
let a = 10;
a **= 20;
console.log("a", a);
//Relational operator:
console.log(10 == "10");
console.log(10 === "10");
console.log(10 !== "10");
//logical operators:
console.log(true && true);
console.log(true || false);
console.log(!false);
//Bitwise operators:
console.log(5 & 3);
console.log(5 | 3);
console.log(~5);
//Terinary operators:
a = 5;
a++;
console.log(a);

a = 11;
console.log(++a);

a = 10;
console.log(--a);

a = 10;
console.log(a--);

c = "5";
console.log(typeof c);
console.log(typeof +c);

//terinary operator
name = 10 < 0 ? "srilakshmi" : "Bhargavi";
console.log(name);

//nulish operator
branch = null;
console.log(branch ?? "CSE");
