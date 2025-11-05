from pypdf import PdfReader, PdfWriter
import math as m

def split_pdf(input_path, output_path, cut_count):
    reader = PdfReader(input_path)
    
    total_pages = len(reader.pages)
    print(f"총 페이지: {total_pages}")

    for i in range(0, m.trunc(int(total_pages) / int(cut_count))):
        writer = PdfWriter()
        cut_count = int(cut_count)
        start_page = i * cut_count
        end_page = (i + 1) * cut_count
        if (end_page >= total_pages):
            end_page = total_pages
        for j in range(start_page, end_page):
            writer.add_page(reader.pages[j])
        path_name = output_path + '_{0}.pdf'.format(i+1)
        with open(path_name, "wb") as f:
            writer.write(f)
        print(f"{start_page}~{end_page} 페이지가 '{path_name}' 로 저장됨.")

    
if __name__ == "__main__":
    print("분할할 파일의 이름 : ")
    input_name = input()
    print("출력할 파일의 이름 : ")
    output_name = input()
    print("분할할 페이지 수 : ")
    cut_count = input()

    split_pdf(input_name, output_name, cut_count)
