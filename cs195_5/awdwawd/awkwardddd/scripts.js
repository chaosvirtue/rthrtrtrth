var navBtns = document.querySelectorAll(".sidebar h3");

var path = window.location.pathname
var currentFile = path.substring(path.lastIndexOf('/')+1,path.length-5)


for(var i = 0; i < navBtns.length; i++){
    navBtns[i].addEventListener("click",changePage)
    if(navBtns[i].id==currentFile){
        navBtns[i].className +=" currentPage"
    }
}



function changePage(){
    window.location.assign(event.target.id+".html");
}

//sidebar functions

var sidebarh2s = document.getElementsByClassName("collapsable_sidebar")
var sidebarcontents = document.getElementsByClassName("side_bar_contents")


for(var i = 0; i<sidebarh2s.length;i++){
    sidebarcontents[i].style.display = "none"
    sidebarh2s[i].addEventListener("click", openBar)
}

function openBar(){
    var icon = event.target.querySelectorAll(".collapsable_icon")
    var selectedd = "b"+event.target.id.substring(1,2)
    var selectedcontents = document.getElementById(selectedd)

    if(selectedcontents.style.display == "none"){
        selectedcontents.style.display = "block"
        icon[0].innerHTML = "-" 
    }else{
        selectedcontents.style.display = "none"
        icon[0].innerHTML = "+"
    }
}