# Chức năng 1: Sử dụng vòng lặp chạy đúng 7 lần để yêu cầu người dùng nhập vào doanh thu của từng ngày (In rõ thông báo từ "Ngày 1" đến "Ngày 7").
def get_weekly_revenue() -> list:
    revenues = []
    for day in range(1, 8):
        while True:
            try:
                revenue = float(input(f"Nhập doanh thu của ngày {day}: "))
                if revenue < 0 :
                    print("Doanh thu không được nhỏ hơn 0!")
                    continue
                revenues.append(revenue)
                break
            except:
                raise ValueError("Doanh thu không hợp lệ!")
    return revenues
            
# Chức năng 2: Sử dụng các biến tích lũy để tính toán:
# Tổng doanh thu của cả tuần.
# Doanh thu trung bình mỗi ngày trong tuần.
def calculate_weekly_revenue(revenues: list) -> tuple:
    total_revenue = sum(revenues)
    avg_revenue = total_revenue / len(revenues)
    return total_revenue, avg_revenue

# Chức năng 3: Đếm xem có bao nhiêu ngày có doanh thu đạt từ 5,000,000 VND trở lên.
def count_high_revenue_days(revenues: list) -> int:
    count = 0
    for revenue in revenues:
        if revenue >= 5_000_000:
            count += 1
    return count

def run():
    weekly_revenue = get_weekly_revenue()
    total_revenue, avg_revenue = calculate_weekly_revenue(weekly_revenue)
    high_revenue_days = count_high_revenue_days(weekly_revenue)

    print("--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---")
    print(f"Tổng doanh thu của cả tuần: {total_revenue} VND")
    print(f"Doanh thu trung bình mỗi ngày: {avg_revenue} VND")
    print(f"Số ngày đạt doanh thu mục tiêu (>= 5,000,000 VND): {high_revenue_days} ngày")

if __name__ == "__main__":
    run()