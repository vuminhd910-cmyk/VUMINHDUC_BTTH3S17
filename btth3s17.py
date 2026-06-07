import sys
import itertools

teams_list = []
match_schedule = []

def input_teams():
    global teams_list
    print("\n--- NHẬP DANH SÁCH ---")
    raw_input = input("Nhập các đội (cách nhau bởi dấu phẩy): ").strip()
    
    if raw_input == "":
        print("Danh sách nhập vào không được để trống")
        return
        
    temp_list = [team.strip().upper() for team in raw_input.split(',') if team.strip() != ""]
    
    unique_teams = []
    for team in temp_list:
        if team not in unique_teams:
            unique_teams.append(team)
            
    teams_list = unique_teams
    print(f"Đã ghi nhận {len(teams_list)} đội: {teams_list}")

def create_schedule(list_data):
    global match_schedule
    print("\n--- LỊCH THI ĐẤU VÒNG BẢNG ---")
    
    if len(list_data) < 2:
        print("Lỗi: Cần tối thiểu 2 đội để tạo lịch thi đấu.")
        return []
        
    combinations = list(itertools.combinations(list_data, 2))
    match_schedule = [f"{team1} vs {team2}" for team1, team2 in combinations]
    
    for idx, match in enumerate(match_schedule, 1):
        print(f"{idx}. {match}")
        
    print(f"Tổng số trận đấu: {len(match_schedule)} trận.")
    return match_schedule

def generate_match_ids(schedule_data):
    print("\n--- MÃ TRẬN ĐẤU (MATCH ID) ---")
    
    if len(schedule_data) == 0:
        print("Vui lòng tạo lịch thi đấu trước khi sinh mã ID.")
        return
        
    for idx, match in enumerate(schedule_data, 1):
        team1, team2 = match.split(' vs ')
        
        code1 = f"{team1[0:3]:X<3}"
        code2 = f"{team2[0:3]:X<3}"
        
        match_id = f"M{idx:02d}-{code1}-{code2}"
        print(f"Trận {idx} ({match}) -> ID: {match_id}")

def main():
    while True:
        print("""
============= ESPORTS MATCHMAKER =============
1. Nhập danh sách Đội tuyển
2. Tạo lịch thi đấu (Combinations)
3. Tạo mã trận đấu tự động (F-String & Cắt chuỗi)
4. Đóng hệ thống
==============================================""")
        
        choice_input = input("Chọn chức năng (1-4): ").strip()
        if not choice_input.isdigit():
            print("Lựa chọn không hợp lệ, lựa chọn phải là số dương từ 1 đến 4")
            continue
            
        choice = int(choice_input)
        
        match choice:
            case 4:
                print("Đang đóng hệ thống bốc thăm. Tạm biệt!")
                sys.exit(0)
            case 1:
                input_teams()
            case 2:
                create_schedule(teams_list)
            case 3:
                generate_match_ids(match_schedule)
            case _:
                print("Lựa chọn nằm ngoài phạm vi 1-4, vui lòng nhập lại")

if __name__ == "__main__":
    main() 