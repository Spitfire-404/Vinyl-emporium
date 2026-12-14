//Ugnius Saltenis (8432593)

function updateCartCookie() {
    document.cookie = "cart=" + localStorage.getItem('cart');
    const cart = JSON.parse(localStorage.getItem("cart") || "{}");
    postCart(cart);
}
let cartSaveQueue = Promise.resolve();

async function postCart(cart) {
    const response = await fetch("cartSave.cgi", {
        method: "POST"
    });

    // Guests can continue using localStorage.
    console.log(response)
}

function addToCart(addString) {
    arr = JSON.parse(localStorage.getItem('cart'));

    if (arr == null) {
        arr = {};
        arr[addString] = 0;
    }
    if (arr[addString] == null) {
        arr[addString] = 0;
    }
    arr[addString]++;
    localStorage.removeItem('cart');
    localStorage.setItem('cart', JSON.stringify(arr));
    updateCartCookie();

    updateCartText();
}
function removeFromCart(remString) {
    arr = JSON.parse(localStorage.getItem('cart'));
    if (arr == null || arr[remString] == null) {
        return;
    }
    if( arr[remString] <= 1) {
        delete arr[remString];


    } else {
        arr[remString]--;

    }
    localStorage.removeItem('cart');
    localStorage.setItem('cart', JSON.stringify(arr));



    updateCartCookie();

    updateCartText();
}

function removeAllFromCart() {
    localStorage.removeItem("cart");
    localStorage.setItem('cart', '{}')
    updateCartCookie();

    updateCartText();
}

function updateCartText() {
    cart = JSON.parse(localStorage.getItem('cart'));
    arr = document.body.getElementsByClassName("cartNotif");
    for (i = 0; i < arr.length; i++) {
        arr[i].parentElement.parentElement.getElementsByClassName("scrollWraper")[0].style.maxHeight = 210;

      if (cart == null) {
          continue;
      }
      if (cart[arr[i].dataset.type] >0 && cart[arr[i].dataset.type] != null) {
        arr[i].innerHTML = cart[arr[i].dataset.type] + " <b>In cart!</b>" + '<a class="Nav" onClick="removeFromCart(' + "'" + arr[i].dataset.type + "'" + ')">Remove?</a>'
        arr[i].parentElement.parentElement.getElementsByClassName("scrollWraper")[0].style.maxHeight = 290;
      } else {
        arr[i].innerHTML = '';
      }

    }
}


updateCartText();
