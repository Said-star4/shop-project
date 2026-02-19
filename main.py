from database import init_db, get_connection

if __name__ == "__main__":
    init_db()

    conn = get_connection()
    cursor = conn.cursor()

    print("\n--- Все заказы с общей суммой ---")

    cursor.execute("""
    SELECT users.name,
           SUM(products.price * order_items.quantity) as total
    FROM orders
    JOIN users ON users.id = orders.user_id
    JOIN order_items ON orders.id = order_items.order_id
    JOIN products ON products.id = order_items.product_id
    GROUP BY orders.id
    """)

    for row in cursor.fetchall():
        print(row)

    # 🔽 ВОТ СЮДА ПИШЕМ ПОДЗАПРОС
    print("\n--- Пользователь с самым большим количеством заказов ---")

    cursor.execute("""
    SELECT name
    FROM users
    WHERE id = (
        SELECT user_id
        FROM orders
        GROUP BY user_id
        ORDER BY COUNT(*) DESC
        LIMIT 1
    )
    """)

    result = cursor.fetchone()
    print(result)

    conn.close()
















































































