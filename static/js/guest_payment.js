var currentOrderId = null;

$.get('/connect/guest_display', function(data) {
    currentOrderId = data.current_order;
    if (currentOrderId && !data.is_paid) {
        $.get('/get_order/' + currentOrderId, function(order) {
            var html = '<p>Заказ #' + order.order_id + '</p>';
            order.items.forEach(function(item) {
                html += '<p>' + item.name + ' x ' + item.qty + ' = ' + item.total + ' руб.</p>';
            });
            html += '<p><b>Общая сумма: ' + order.total_price + ' руб.</b></p>';
            document.getElementById('order_info').innerHTML = html;
            document.getElementById('pay_btn').style.display = 'block';
        });
    } else if (data.is_paid) {
        document.getElementById('order_info').innerHTML = '<p>Заказ уже оплачен</p>';
    } else {
        document.getElementById('order_info').innerHTML = '<p>Нет активного заказа</p>';
    }
});

function payOrder() {
    if (!currentOrderId) return;
    $.ajax({
        type: 'POST',
        url: '/pay_order',
        dataType: 'json',
        contentType: 'application/json',
        data: JSON.stringify({ order_id: currentOrderId }),
        success: function(response) {
            alert('Заказ оплачен!');
            document.getElementById('order_info').innerHTML = '<p>Заказ оплачен. Спасибо!</p>';
            document.getElementById('pay_btn').style.display = 'none';
        }
    });
}