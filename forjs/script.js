
console.log("javascript loaded")
// Arrow Function

const show = (msg) => {
    document.getElementById("output").innerHTML += msg + "<br>";
};

let numbers = [10,20,30];

show("Original Array : " + numbers);

show("Length : " + numbers.length);


numbers.push(40);

show("After Push : " + numbers);



numbers.pop();

show("After Pop : " + numbers);


numbers.shift();

show("After Shift : " + numbers);


numbers.unshift(5);

show("After Unshift : " + numbers);



let square = numbers.map(num => num*num);

show("Map (Square): " + square);



let greater = numbers.filter(num=>num>10);

show("Filter (>10): " + greater);



let total = numbers.reduce((sum,num)=>sum+num,0); //single value output

show("Reduce Sum : " + total);
// DOM Manipulation

document.getElementById("title").style.color="blue";

document.querySelector("h2").style.color="green";


document.getElementById("btn").onclick=function(){

alert("Button Clicked");

};


document.getElementById("keyboard").onkeydown=function(){

document.getElementById("keyOutput").innerHTML="Key Pressed";

};


document.getElementById("keyboard").onkeyup=function(){

document.getElementById("keyOutput").innerHTML="You Typed : "+this.value;

};
document.getElementById("course").onchange=function(){

document.getElementById("selected").innerHTML=

"Selected : "+this.value;

};



document.getElementById("studentForm").onsubmit=function(event){

event.preventDefault();

let name=document.getElementById("name").value;

alert("Form Submitted by "+name);

};