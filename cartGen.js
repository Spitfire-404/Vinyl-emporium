//Ugnius Saltenis (8432593)
generate();

function update() {
  cartTable = document.body.getElementsByClassName("cartTable")[0];
  size = cartTable.rows.length
  for (i = 0; i < size-2; i++){
    cartTable.deleteRow(1);
  }

  generate();
}
function generate() {

    cartTable = document.body.getElementsByClassName("cartTable")[0];

    arr = JSON.parse(localStorage.getItem('cart'));
    if (arr == null) {
        return;
    }

    obj = document.getElementsByClassName('paths')[0];
    paths = JSON.parse(obj.innerHTML);


    for (k in arr){
        if (arr[k] == 0) {
              continue;
        }
        row = cartTable.insertRow(1);
        tempP = document.createElement('p');
        tempP.innerText = (k + " ordered: " + arr[k]);
        row.insertCell().appendChild(tempP);
        tempImg = new Image(100);
        tempImg.src = paths[k];

        row.insertCell().appendChild(tempImg);
        row.childNodes[1].innerHTML += '<b><a onclick="removeFromCart('+ "'" +k+ "'" +');update()" style="justify-self: center; font-size: 10pt;">click to Remove!</a></b>';
  }

  if (cartTable.rows.length === 2) {
    row = cartTable.insertRow(1);
    tempP = document.createElement('p');
    tempP.innerHTML = ("<b>Nothing to see yet</b> :(");

    row.insertCell().appendChild(tempP);
  }
}
