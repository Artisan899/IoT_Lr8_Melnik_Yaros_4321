function get_climate_data() {
    $.ajax({
        type: 'GET',
        url: '/connect/climate',
        dataType: 'json',
        contentType: 'application/json',
        success: function (response) {
            document.getElementById("climate_device_id").value = response["device_id"];
            document.getElementById("climate_controller_id").value = response["controller_id"];
            document.getElementById("climate_current_temp").value = response["current_temp"];
            document.getElementById("climate_status").value = response["status"];
            document.getElementById("climate_location").value = response["location"];
            document.getElementById("climate_zone").value = response["zone"];
            document.getElementById("climate_target_temp").value = response["target_temp"];
            document.getElementById("climate_mode").value = response["mode"];
        }
    });
}

function send_climate_settings() {
    var data = {
        status: document.getElementById("climate_status").value,
        location: document.getElementById("climate_location").value,
        zone: document.getElementById("climate_zone").value,
        target_temp: document.getElementById("climate_target_temp").value,
        mode: document.getElementById("climate_mode").value
    };

    $.ajax({
        type: 'POST',
        url: '/update/climate',
        dataType: 'json',
        contentType: 'application/json',
        data: JSON.stringify(data),
        success: function (response) {
            console.log("Настройки отправлены:", response);
            get_climate_data();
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


$(document).ready(function() {
    document.getElementById("climate_status").value = "";
    document.getElementById("climate_location").value = "";
    document.getElementById("climate_zone").value = "";
    document.getElementById("climate_target_temp").value = "";
    document.getElementById("climate_mode").value = "";
});