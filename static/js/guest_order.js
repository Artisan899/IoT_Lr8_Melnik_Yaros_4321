var cart = {};
var menu = [];

$(document).ready(function() {
    $.get('/get_menu', function(data) {
        menu = data;
        var html = '';
        data.forEach(function(item, index) {
            cart[item.name] = 0;
            html += '<p>' + item.name + ' — ' + item.price + ' руб. ';
            html += '<button onclick="changeQty(\'' + item.name + '\', -1)">-</button> ';
            html += '<span id="qty_' + index + '">0</span> ';
            html += '<button onclick="changeQty(\'' + item.name + '\', 1)">+</button></p>';
        });
        document.getElementById('menu_items').innerHTML = html;
    });
});

function changeQty(name, delta) {
    cart[name] += delta;
    if (cart[name] < 0) cart[name] = 0;
    updateCart();
}

function updateCart() {
    var cartHtml = '';
    var total = 0;
    menu.forEach(function(item, index) {
        var qty = cart[item.name];
        document.getElementById('qty_' + index).innerText = qty;
        if (qty > 0) {
            var subtotal = qty * item.price;
            cartHtml += '<p>' + item.name + ' x ' + qty + ' = ' + subtotal + ' руб.</p>';
            total += subtotal;
        }
    });
    document.getElementById('cart').innerHTML = cartHtml || '<p>Пусто</p>';
    document.getElementById('total_price').innerText = total;
}

function placeOrder() {
    var items = [];
    for (var name in cart) {
        if (cart[name] > 0) {
            items.push({ name: name, qty: cart[name] });
        }
    }
    if (items.length === 0) {
        alert('Выберите хотя бы одно блюдо');
        return;
    }
    $.ajax({
        type: 'POST',
        url: '/place_order',
        dataType: 'json',
        contentType: 'application/json',
        data: JSON.stringify({ items: items }),
        success: function(response) {
            alert('Добавлено к заказу #' + response.order_id + '! Сумма: ' + response.total_price + ' руб.');
            window.location.href = '/guest';
        }
    });
}