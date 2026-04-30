$(document).ready(function() {
    update_tables_info();
});

function update_tables_info() {
    $.ajax({
        type: 'GET',
        url: '/connect/guests_screen',
        dataType: 'json',
        contentType: 'application/json',
        success: function (response) {
            document.getElementById("free_tables").value = response["free_tables"];
            document.getElementById("occupied_tables").value = response["occupied_tables"];

            var all_tables = response["all_tables"];
            var free_list = [];
            var occupied_list = [];
            for (var i = 1; i <= 10; i++) {
                if (all_tables[i] === "свободен") {
                    free_list.push(i);
                } else {
                    occupied_list.push(i);
                }
            }
            document.getElementById("free_tables_list").value = free_list.join(", ") || "нет";
            document.getElementById("occupied_tables_list").value = occupied_list.join(", ") || "нет";
        }
    });
}

function occupy_table() {
    var table_number = document.getElementById("table_number").value;
    $.ajax({
        type: 'POST',
        url: '/occupy_table',
        dataType: 'json',
        contentType: 'application/json',
        data: JSON.stringify({ table_number: table_number }),
        success: function (response) {
            update_tables_info();
            document.getElementById("table_number").value = "";
            alert("Гость размещён за стол " + table_number);
        },
        error: function(xhr) {
            var msg = "Ошибка";
            if (xhr.responseJSON && xhr.responseJSON.message) {
                msg = xhr.responseJSON.message;
            }
            alert(msg);
        }
    });
}

function free_table() {
    var table_number = document.getElementById("table_number").value;
    $.ajax({
        type: 'POST',
        url: '/free_table',
        dataType: 'json',
        contentType: 'application/json',
        data: JSON.stringify({ table_number: table_number }),
        success: function (response) {
            update_tables_info();
            document.getElementById("table_number").value = "";
            alert("Стол " + table_number + " освобождён");
        },
        error: function(xhr) {
            var msg = "Ошибка";
            if (xhr.responseJSON && xhr.responseJSON.message) {
                msg = xhr.responseJSON.message;
            }
            alert(msg);
        }
    });
}