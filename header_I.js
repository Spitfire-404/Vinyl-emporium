//Ugnius Saltenis (8432593)
const template = document.createElement('header');

const text = await fetch('header.php').then(r => r.text());
template.innerHTML = text;

document.getElementById("headerHere").replaceWith(template)
