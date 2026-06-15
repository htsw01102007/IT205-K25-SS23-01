import os

def create_log_dir(dir_name: str):
    """
    Tạo thư mục lưu trữ log.
    Sử dụng os.path.exists để kiểm tra an toàn, tránh lỗi FileExistsError.
    """
    if not os.path.exists(dir_name):
        os.makedirs(dir_name)