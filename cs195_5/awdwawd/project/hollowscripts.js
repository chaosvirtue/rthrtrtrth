//menu bar code
var menubarBtns = document.querySelectorAll(".menuBar button");

for(var i=0; i<menubarBtns.length; i++){
    menubarBtns[i].addEventListener("click", changePage);
}

function changePage(){
    window.location.assign(event.target.id+".html");
}

var menubarIcon = document.getElementById("menubarIcon")
menubarIcon.addEventListener("click", goHome)

function goHome(){
    window.location.assign("about.html");
}