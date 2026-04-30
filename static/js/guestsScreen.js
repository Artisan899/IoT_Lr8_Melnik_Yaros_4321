$(document).ready(function() {
    document.getElementById("gs_status").value = "";
    document.getElementById("gs_location").value = "";
});

function get_guests_screen_data() {
    $.ajax({
        type: 'GET',
        url: '/connect/guests_screen',
        dataType: 'json',
        contentType: 'application/json',
        success: function (response) {
            document.getElementById("gs_device_id").value = response["device_id"];
            document.getElementById("gs_screen_id").value = response["screen_id"];
            document.getElementById("gs_free_tables").value = response["free_tables"];
            document.getElementById("gs_occupied_tables").value = response["occupied_tables"];
            document.getElementById("gs_status").value = response["status"];
            document.getElementById("gs_location").value = response["location"];
        }
    });
}

function send_guests_screen_settings() {
    var data = {
        status: document.getElementById("gs_status").value,
        location: document.getElementById("gs_location").value
    };

    $.ajax({
        type: 'POST',
        url: '/update/guests_screen',
        dataType: 'json',
        contentType: 'application/json',
        data: JSON.stringify(data),
        success: function (response) {
            console.log("Настройки отправлены:", response);
            get_guests_screen_data();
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