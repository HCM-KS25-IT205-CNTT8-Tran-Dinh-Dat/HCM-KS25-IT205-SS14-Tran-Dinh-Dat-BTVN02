# Biến toàn cục lưu tổng điểm hiện tại của khách hàng
total_points = 100

# Hàm cộng điểm thưởng
def add_reward_points(points_earned):
    # Cố gắng lấy tổng điểm cũ cộng thêm điểm mới
    global total_points    
    total_points = total_points + points_earned
    print("Đã cộng thêm", points_earned, "điểm.")

# Khách mua hàng được thưởng 50 điểm
add_reward_points(50)

# In ra kết quả
print("Tổng điểm hiện tại của khách hàng:", total_points)




# cách 2

# Biến toàn cục
total_points = 100


def add_reward_points(current_points, points_earned):
    new_total = current_points + points_earned
    return new_total


total_points = add_reward_points(total_points, 50)

print("Đã cộng thêm 50 điểm.")
print("Tổng điểm hiện tại của khách hàng:", total_points)