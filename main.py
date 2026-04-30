from flask import Flask, jsonify, render_template, request
import threading
from classes.climate_controller import ClimateController
from classes.guest_display import GuestDisplay
from classes.guests_screen import GuestsScreen
from classes.kitchen_screen import KitchenScreen
from classes.database import Database
from logger import Logger

logger = Logger('smart_restaurant')

app = Flask(__name__)

db = Database()

# Экземпляры пример
climate = ClimateController(
    device_id=1, status="Вкл", location="зал",
    controller_id=101, zone="основной зал"
)
guest_display = GuestDisplay(
    device_id=2, status="Вкл", location="зал",
    display_id=201, table_number=1, database=db
)
guests_screen = GuestsScreen(
    device_id=3, status="Вкл", location="вход",
    screen_id=301, occupied_tables=1
)
kitchen_screen = KitchenScreen(
    device_id=4, status="Вкл", location="кухня",
    screen_id=401, station="горячий цех", database=db
)
kitchen_hot = KitchenScreen(
    device_id=5, status="Вкл", location="кухня",
    screen_id=411, station="Горячий цех", database=db
)
kitchen_cold = KitchenScreen(
    device_id=6, status="Вкл", location="кухня",
    screen_id=421, station="Холодный цех", database=db
)
kitchen_bar = KitchenScreen(
    device_id=7, status="Вкл", location="кухня",
    screen_id=431, station="Бар", database=db
)

# мейн рут (всего один)
@app.route('/')
def admin():
    return render_template('admin.html')

# климат контроллер руты
@app.route('/climate')
def climate_page():
    return render_template('climateController.html')

@app.route('/connect/climate')
def connect_climate():
    return climate.connect(), 200, {'Content-Type': 'application/json'}

@app.route('/update/climate', methods=['POST'])
def update_climate():
    data = request.get_json()
    success = climate.update_settings(
        status=data.get('status', ''),
        location=data.get('location', ''),
        zone=data.get('zone', ''),
        target_temp=data.get('target_temp', ''),
        mode=data.get('mode', '')
    )
    if success:
        return jsonify({'status': 'ok'})
    else:
        return jsonify({'status': 'error', 'message': 'Ошибка корректности данных'}), 400


# Кухонный экран руты МЕЙН
@app.route('/kitchen_screen')
def kitchen_screen_page():
    return render_template('kitchenScreen.html')

@app.route('/connect/kitchen_screen')
def connect_kitchen_screen():
    return kitchen_screen.connect(), 200, {'Content-Type': 'application/json'}

@app.route('/update/kitchen_screen', methods=['POST'])
def update_kitchen_screen():
    data = request.get_json()
    success = kitchen_screen.update_settings(
        status=data.get('status', ''),
        location=data.get('location', ''),
        station=data.get('station', ''),
        orders_queue=data.get('orders_queue', '')
    )
    if success:
        return jsonify({'status': 'ok'})
    else:
        return jsonify({'status': 'error', 'message': 'Ошибка корректности данных'}), 400

# Кух экраны руты побочки
@app.route('/kitchen')
def kitchen_page():
    return render_template('kitchen.html')

@app.route('/connect/kitchen_hot')
def connect_kitchen_hot():
    return kitchen_hot.connect(), 200, {'Content-Type': 'application/json'}

@app.route('/connect/kitchen_cold')
def connect_kitchen_cold():
    return kitchen_cold.connect(), 200, {'Content-Type': 'application/json'}

@app.route('/connect/kitchen_bar')
def connect_kitchen_bar():
    return kitchen_bar.connect(), 200, {'Content-Type': 'application/json'}

# руты дисплей АДМИН
@app.route('/guest_display')
def guest_display_page():
    return render_template('guestDisplay.html')

@app.route('/connect/guest_display')
def connect_guest_display():
    return guest_display.connect(), 200, {'Content-Type': 'application/json'}

@app.route('/update/guest_display', methods=['POST'])
def update_guest_display():
    data = request.get_json()
    success = guest_display.update_settings(
        status=data.get('status', ''),
        location=data.get('location', ''),
        table_number=data.get('table_number', ''),
        current_order=data.get('current_order', ''),
        waiter_called=data.get('waiter_called', ''),
        is_paid=data.get('is_paid', '')
    )
    if success:
        return jsonify({'status': 'ok'})
    else:
        return jsonify({'status': 'error', 'message': 'Ошибка корректности данных'}), 400

# руты ОБЩЕГО ДИСПЛЕЯ маленький который
@app.route('/guests_screen')
def guests_screen_page():
    return render_template('guestsScreen.html')

@app.route('/connect/guests_screen')
def connect_guests_screen():
    return guests_screen.connect(), 200, {'Content-Type': 'application/json'}

@app.route('/update/guests_screen', methods=['POST'])
def update_guests_screen():
    data = request.get_json()
    success = guests_screen.update_settings(
        status=data.get('status', ''),
        location=data.get('location', '')
    )
    if success:
        return jsonify({'status': 'ok'})
    else:
        return jsonify({'status': 'error', 'message': 'Ошибка корректности данных'}), 400


# Руты админа ДЛЯ СТОЛА
@app.route('/tables')
def tables_page():
    return render_template('tables.html')

@app.route('/occupy_table', methods=['POST'])
def occupy_table():
    data = request.get_json()
    table_number = int(data.get('table_number', 0))
    if 1 <= table_number <= 10:
        success = guests_screen.occupy_table(table_number)
        if success:
            return jsonify({'status': 'ok', 'free_tables': guests_screen.free_tables,
                           'occupied_tables': guests_screen.occupied_tables,
                           'all_tables': guests_screen.all_tables})
        else:
            return jsonify({'status': 'error', 'message': f'Стол {table_number} уже занят'}), 400
    return jsonify({'status': 'error', 'message': 'Допустимы столы от 1 до 10'}), 400

@app.route('/free_table', methods=['POST'])
def free_table():
    data = request.get_json()
    table_number = int(data.get('table_number', 0))
    if 1 <= table_number <= 10:
        success = guests_screen.free_table(table_number)
        if success:
            return jsonify({'status': 'ok', 'free_tables': guests_screen.free_tables,
                           'occupied_tables': guests_screen.occupied_tables,
                           'all_tables': guests_screen.all_tables})
        else:
            return jsonify({'status': 'error', 'message': f'Стол {table_number} уже свободен'}), 400
    return jsonify({'status': 'error', 'message': 'Допустимы столы от 1 до 10'}), 400

# Руты ГОСТЕВОГО ДИСПЛЕЙ ГОСТЬ (много мелких)
@app.route('/guest')
def guest_page():
    return render_template('guest.html')

@app.route('/guest/menu')
def guest_menu():
    return render_template('guest_menu.html')

@app.route('/guest/order')
def guest_order():
    return render_template('guest_order.html')

@app.route('/guest/payment')
def guest_payment():
    return render_template('guest_payment.html')

@app.route('/get_menu')
def get_menu():
    return jsonify(db.tables["menu"])

@app.route('/get_order/<int:order_id>')
def get_order(order_id):
    order = db.get_order(order_id)
    if order:
        return jsonify(order)
    return jsonify({'status': 'error', 'message': 'Заказ не найден'}), 404

@app.route('/get_first_order/<station>')
def get_first_order(station):
    active = db.get_active_orders(station)
    if active:
        first = active[0]
        return jsonify({'order_id': first['order_id'], 'station': station})
    return jsonify({'status': 'error', 'message': 'Нет активных заказов'}), 404

@app.route('/serve_order', methods=['POST'])
def serve_order():
    data = request.get_json()
    order_id = data.get('order_id')
    station = data.get('station')
    order = db.mark_order_served(order_id, station)
    if order:
        return jsonify({'status': 'ok'})
    return jsonify({'status': 'error', 'message': 'Заказ не найден'}), 400


@app.route('/place_order', methods=['POST'])
def place_order():
    data = request.get_json()
    items = data.get('items', [])

    existing_order = None
    for order in db.tables["orders"]:
        if order["table_number"] == guest_display.table_number and not order["is_paid"]:
            existing_order = order
            break

    if existing_order:
        for item in items:
            menu_item = db.get_menu_item(item["name"])
            if menu_item:
                qty = item["qty"]
                price = menu_item["price"] * qty
                existing_order["items"].append({
                    "name": item["name"],
                    "qty": qty,
                    "price_per_unit": menu_item["price"],
                    "total": price,
                    "station": menu_item["station"]

                })
                existing_order["total_price"] += price
        order = existing_order
        print(f'[Database] Обновлён заказ #{order["order_id"]}, новая сумма {order["total_price"]} руб.')
    else:
        order = db.add_order(guest_display.table_number, items)

    guest_display.current_order = order["order_id"]
    guest_display.is_paid = False
    logger.log_order(order["order_id"], guest_display.table_number, order["items"], order["total_price"])
    return jsonify(order)

@app.route('/pay_order', methods=['POST'])
def pay_order():
    data = request.get_json()
    order_id = data.get('order_id')
    order = db.pay_order(order_id)
    if order:
        guest_display.is_paid = True
        logger.log_payment(order_id, order["total_price"])
        return jsonify({'status': 'ok', 'order': order})
    return jsonify({'status': 'error', 'message': 'Заказ не найден'}), 400

@app.route('/call_waiter', methods=['POST'])
def call_waiter():
    guest_display.call_waiter()
    threading.Timer(20.0, guest_display.reset_call_waiter).start()
    return jsonify({'status': 'ok', 'waiter_called': True})

@app.route('/analytics')
def analytics():
    avg = logger.avg_order_price()
    max_price = logger.max_order_price()
    return render_template('analytics.html', avg=avg, max_price=max_price)


if __name__ == '__main__':
    app.run(debug=True, port=5007)