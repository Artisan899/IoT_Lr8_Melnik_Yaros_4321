$(document).ready(function() {
    document.getElementById("gd_status").value = "";
    document.getElementById("gd_location").value = "";
    document.getElementById("gd_table_number").value = "";
    document.getElementById("gd_current_order").value = "";
    document.getElementById("gd_waiter_called").value = "";
    document.getElementById("gd_is_paid").value = "";
});

function get_guest_display_data() {
    $.ajax({
        type: 'GET',
        url: '/connect/guest_display',
        dataType: 'json',
        contentType: 'application/json',
        success: function (response) {
            document.getElementById("gd_device_id").value = response["device_id"];
            document.getElementById("gd_display_id").value = response["display_id"];
            document.getElementById("gd_status").value = response["status"];
            document.getElementById("gd_location").value = response["location"];
            document.getElementById("gd_table_number").value = response["table_number"];
            document.getElementById("gd_current_order").value = response["current_order"] || "";
            document.getElementById("gd_waiter_called").value = response["waiter_called"];
            document.getElementById("gd_is_paid").value = response["is_paid"];
        }
    });
}

function send_guest_display_settings() {
    var data = {
        status: document.getElementById("gd_status").value,
        location: document.getElementById("gd_location").value,
        table_number: document.getElementById("gd_table_number").value,
        current_order: document.getElementById("gd_current_order").value,
        waiter_called: document.getElementById("gd_waiter_called").value,
        is_paid: document.getElementById("gd_is_paid").value
    };

    $.ajax({
        type: 'POST',
        url: '/update/guest_display',
        dataType: 'json',
        contentType: 'application/json',
        data: JSON.stringify(data),
        success: function (response) {
            console.log("Настройки отправлены:", response);
            get_guest_display_data();
            alert("Настройки успешно обновлены!");
        },
        error: function(xhr, status, error) {
            var msg = "Ошибка при отправке настроек";
            if (xhr.responseJSON && xhr.responseJSON.message) {
                msg = xhr.responseJSON.message;
            }
            console.error("Ошибка:", msg);
            alert(msg);
        }
    });
}