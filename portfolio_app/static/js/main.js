window.onload=function(){

document.getElementById("loader").style.display="none";

}

AOS.init({

duration:1000,

once:true

});

new Typed("#typing",{

strings:[

"Python Developer",

"Django Developer",

"Backend Developer",

"Web Developer",

"BCA Graduate"

],

typeSpeed:80,

backSpeed:40,

loop:true

});

window.addEventListener("load",function(){

document.querySelectorAll(".skill-progress").forEach(function(bar){

bar.style.width=bar.dataset.width+"%";

});

});

const search=document.getElementById("projectSearch");

if(search){

search.addEventListener("keyup",function(){

let filter=this.value.toLowerCase();

document.querySelectorAll(".project-card").forEach(card=>{

let title=card.innerText.toLowerCase();

card.style.display=title.includes(filter)
?"block":"none";

});

});

}

window.addEventListener("scroll",()=>{

const winScroll=document.documentElement.scrollTop;

const height=document.documentElement.scrollHeight-document.documentElement.clientHeight;

const scrolled=(winScroll/height)*100;

document.getElementById("progressBar").style.width=scrolled+"%";

});

const topBtn=document.getElementById("topBtn");

window.addEventListener("scroll",()=>{

topBtn.style.display=window.scrollY>300?"block":"none";

});

topBtn.onclick=()=>{

window.scrollTo({

top:0,

behavior:"smooth"

});

};

const sections=document.querySelectorAll("section");
const navLinks=document.querySelectorAll(".navbar a");

window.addEventListener("scroll",()=>{

let current="";

sections.forEach(section=>{

const top=section.offsetTop-120;

if(window.scrollY>=top){

current=section.getAttribute("id");

}

});

navLinks.forEach(link=>{

link.classList.remove("active");

if(link.getAttribute("href")==="#"+current){

link.classList.add("active");

}

});

});

const glow = document.querySelector(".cursor-glow");

if (glow) {
    document.addEventListener("mousemove", function(e) {
        glow.style.left = e.clientX + "px";
        glow.style.top = e.clientY + "px";
    });
}

console.log("Main JS Loaded");