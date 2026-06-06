raw_logs = []
processed_logs = []

def clean_log_data():
    global raw_logs
    
    print("\n--- NẠP DỮ LIỆU LOG ---")
    user_input = input("Nhập chuỗi log thô (cách nhau bởi dấu ;): ")
    
    if not user_input.strip():
        print("Không được để trống ô nhập nhé!")
        return

    junk_chars = "!@#$"
    mapping_table = str.maketrans("", "", junk_chars)
    cleaned_string = user_input.translate(mapping_table)
    
    parts = cleaned_string.split(";")
    raw_logs = [part.strip() for part in parts if part.strip()]
    
    print(f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống.")

def filter_high_alerts():
    global raw_logs, processed_logs
    
    print("\n--- LỌC CẢNH BÁO ---")
    
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return
        
    processed_logs = [
        log for log in raw_logs 
        if "ERROR" in log.upper() or "CRITICAL" in log.upper()
    ]
    
    if not processed_logs:
        print("Không tìm thấy cảnh báo nguy hiểm nào cả.")
        return
        
    print(f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:")
    for idx, alert in enumerate(processed_logs, 1):
        print(f"- {alert}")

def mask_single_ip(word):
    if "." in word and word.count(".") == 3:
        ip_parts = word.split(".")
        if len(ip_parts) == 4 and ip_parts[0].isdigit() and ip_parts[1].isdigit():
            ip_parts[2] = "*"
            ip_parts[3] = "*"
            return ".".join(ip_parts)
    return word

def mask_ip_addresses():
    global processed_logs
    
    print("\n--- MÃ HÓA IP ---")
    
    if not raw_logs:
        print("Chưa có dữ liệu log, vui lòng thực hiện chức năng 1.")
        return
        
    if not processed_logs:
        print("Danh sách cảnh báo trống, cần thực hiện chức năng 2 trước.")
        return
        
    masked_report = []
    
    for idx, current_log in enumerate(processed_logs):
        words = current_log.split()
        for i in range(len(words)):
            words[i] = mask_single_ip(words[i])
        updated_log = " ".join(words)
        masked_report.append(updated_log)
        
    print("Báo cáo log an toàn:")
    for idx, log in enumerate(masked_report, 1):
        print(f"{idx}. {log}")

def main():
    while True:
        print("\n============= SECURITY LOG ANALYZER =============")
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
        print("3. Mã hóa địa chỉ IP (Masking)")
        print("4. Đóng hệ thống")
        print("=================================================")
        
        choice = input("Chọn chức năng (1-4): ").strip()
        
        match choice:
            case "1":
                clean_log_data()
            case "2":
                filter_high_alerts()
            case "3":
                mask_ip_addresses()
            case "4":
                print("\nTạm biệt!")
                break
            case _:
                print("Lựa chọn không đúng rồi!Mới nhập lại từ 1 đến 4 nhé")

main()