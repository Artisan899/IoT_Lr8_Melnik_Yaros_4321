var currentStation = "";
var firstOrderId = null;

function loadKitchenByStation() {
    currentStation = document.getElementById("ks_station_select").value;
    if (!currentStation) {
        document.getElementById("orders_list").innerHTML = "<p>Выберите цех для просмотра заказов</p>";
        document.getElementById("ks_orders_count").value = "0";
        document.getElementById("serve_btn").style.display = "none";
        firstOrderId = null;
        return;
    }

    var url = "";
    if (currentStation === "Горячий цех") {
        url = "/connect/kitchen_hot";
    } else if (currentStation === "Холодный цех") {
        url = "/connect/kitchen_cold";
    } else if (currentStation === "Бар") {
        url = "/connect/kitchen_bar";
    }

    $.ajax({
        type: 'GET',
        url: url,
        dataType: 'json',
        contentType: 'application/json',
        success: function (response) {
            document.getElementById("ks_device_id").value = response["device_id"];
            document.getElementById("ks_screen_id").value = response["screen_id"];
            document.getElementById("ks_orders_count").value = response["orders_count"];

            var orders = response["orders_queue"];
            var html = "<p><b>Станция:</b> " + currentStation + "</p>";
            html += "<p><b>Количество позиций:</b> " + response["orders_count"] + "</p>";

            if (orders && orders.length > 0) {
                html += "<ul>";
                orders.forEach(function(item) {
                    html += "<li>" + item + "</li>";
                });
                html += "</ul>";
                document.getElementById("serve_btn").style.display = "block";

                $.ajax({
                    type: 'GET',
                    url: '/get_first_order/' + encodeURIComponent(currentStation),
                    dataType: 'json',
                    success: function(resp) {
                        firstOrderId = resp.order_id;
                    }
                });
            } else {
                html += "<p>Нет активных заказов</p>";
                document.getElementById("serve_btn").style.display = "none";
                firstOrderId = null;
            }

            document.getElementById("orders_list").innerHTML = html;
        },
        error: function(xhr) {
            document.getElementById("orders_list").innerHTML = "<p>Ошибка загрузки заказов</p>";
        }
    });
}

function serveFirstOrder() {
    if (!firstOrderId || !currentStation) return;

    $.ajax({
        type: 'POST',
        url: '/serve_order',
        dataType: 'json',
        contentType: 'application/json',
        data: JSON.stringify({ order_id: firstOrderId, station: currentStation }),
        success: function(response) {
            alert("Заказ #" + firstOrderId + " отдан!");
            loadKitchenByStation();
        },
        error: function(xhr) {
            alert("Ошибка при отметке заказа");
        }
    });
}

setInterval(function() {
    if (currentStation) {
        loadKitchenByStation();
    }
}, 5000);