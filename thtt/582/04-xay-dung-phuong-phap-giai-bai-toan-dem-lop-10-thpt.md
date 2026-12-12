---
layout: thtt_article
title: "Xây dựng phương pháp giải bài toán đếm lớp 10 trung học phổ thông"
slug: "xay-dung-phuong-phap-giai-bai-toan-dem-lop-10-thpt"
section: "Diễn đàn Dạy học Toán"
author: "Phạm Thị Nga (GV THPT Vĩnh Lộc, Vĩnh Lộc, Thanh Hoá)"
issue: 582
month: 12
year: 2025
magazine_pages: "12–18"
pages: "12–18"
lang: vi
permalink: /thtt/582/xay-dung-phuong-phap-giai-bai-toan-dem-lop-10-thpt/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/582/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn Dạy học Toán">
</figure>

Trong CTGDPT mới, Xác suất và Thống kê được Bộ GD&ĐT đưa vào giảng dạy từ cấp THCS, được giảng dạy khá hoàn thiện ở bậc THPT. Trong quá trình giảng dạy, tôi mạnh dạn xây dựng phương pháp giải bài toán đếm cho học sinh lớp 10 như một tài liệu hỗ trợ học sinh tự học, tự nghiên cứu tìm cách giải quyết vấn đề theo tinh thần của Thông tư 29/2024/TT-BGDĐT.

## 1. Cơ sở lí luận của các phương pháp đếm

### 1.1. Quy tắc đếm

**a) Quy tắc cộng:** Một công việc được hoàn thành bởi một trong hai hành động. Nếu hành động thứ nhất có $$m$$ cách thực hiện, hành động thứ hai có $$n$$ cách thực hiện không trùng với bất kì cách nào của hành động thứ nhất thì công việc đó có $$m+n$$ cách thực hiện. Nếu $$A \cap B = \emptyset$$ thì $$\lvert A \cup B\rvert  = \lvert A\rvert  + \lvert B\rvert $$.

Quy tắc cộng mở rộng (nguyên lí bù trừ):

$$\begin{aligned}
\lvert A \cup B\rvert  &= \lvert A\rvert  + \lvert B\rvert  - \lvert A \cap B\rvert ; \\
\lvert A \cup B \cup C\rvert  &= \lvert A\rvert  + \lvert B\rvert  + \lvert C\rvert  - \lvert A \cap B\rvert  - \lvert A \cap C\rvert  - \lvert B \cap C\rvert  + \lvert A \cap B \cap C\rvert ; \\
\lvert A_1 \cup A_2 \cup \dots \cup A_n\rvert  &= \sum_{1 \le i \le n} \lvert A_i\rvert  - \sum_{1 \le i < j \le n} \lvert A_i \cap A_j\rvert  + \dots + (-1)^{n+1}\lvert A_1 \cap A_2 \cap \dots \cap A_n\rvert .
\end{aligned}$$

**b) Quy tắc nhân:** Một công việc được hoàn thành bởi hai hành động liên tiếp. Nếu có $$m$$ cách thực hiện hành động thứ nhất và ứng với mỗi cách đó có $$n$$ cách thực hiện hành động thứ hai thì có $$m \cdot n$$ cách hoàn thành công việc. Về mặt tập hợp: $$\lvert A \times B\rvert  = \lvert A\rvert  \times \lvert B\rvert $$.

### 1.2. Hoán vị, Chỉnh hợp, Tổ hợp

- **Hoán vị:** $$P_n = n! = n(n-1)(n-2)\cdots 3\cdot 2\cdot 1$$, quy ước $$0! = 1$$.
- **Chỉnh hợp:** $$A_n^k = \dfrac{n!}{(n-k)!}$$ ($$1 \le k \le n$$).
- **Tổ hợp:** $$C_n^k = \dfrac{n!}{k!(n-k)!}$$ ($$0 \le k \le n$$).

## 2. Các phương pháp đếm

### 2.1. Phương pháp đếm trực tiếp

Liệt kê các trường hợp cụ thể có thể xảy ra rồi dùng quy tắc cộng (hỗ trợ bằng sơ đồ cây, bảng hai chiều, ...).

**Thí dụ 1.** *Hỏi có bao nhiêu kết quả có thể xảy ra khi lần lượt gieo ba đồng xu cân đối đồng chất và phân biệt?*

- *Cách 1 (Sơ đồ hình cây):* Liệt kê được $$\Omega = \{\text{SSS}; \text{SSN}; \text{SNS}; \text{SNN}; \text{NSS}; \text{NSN}; \text{NNS}; \text{NNN}\}$$, gồm $$8$$ kết quả.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/582/figures/art04-fig01.svg' | relative_url }}" alt="Sơ đồ hình cây khi gieo ba đồng xu">
</figure>

- *Cách 2 (Quy tắc nhân):* $$2 \cdot 2 \cdot 2 = 8$$ kết quả.

**Thí dụ 2.** *Hỏi có bao nhiêu kết quả có thể xảy ra khi lần lượt gieo hai con xúc xắc cân đối đồng chất và phân biệt?*

- *Cách 1 (Bảng hai chiều):* Lập bảng $$6 \times 6$$ gồm các cặp $$(i; j)$$ với $$1 \le i, j \le 6$$, thu được $$36$$ kết quả.
- *Cách 2 (Quy tắc nhân):* $$6 \cdot 6 = 36$$ kết quả.

**Thí dụ 3.** *Cho tập hợp $$A = \{0; 1; 2; 3; \dots; 9\}$$, hỏi có bao nhiêu tập con gồm ba phần tử của $$A$$ có tổng bằng $$10$$?*

Dùng kĩ thuật "lùa cừu vào chuồng" (duyệt tăng dần, không quay lại):
- Bắt đầu từ $$0$$: $$(0;1;9), (0;2;8), (0;3;7), (0;4;6)$$.
- Bắt đầu từ $$1$$: $$(1;2;7), (1;3;6), (1;4;5)$$.
- Bắt đầu từ $$2$$: $$(2;3;5)$$.

Tổng cộng có $$8$$ tập con thỏa mãn.

### 2.2. Phương pháp đếm theo vị trí

**Thí dụ.** *Biển số xe máy của tỉnh $$A$$ (không kể mã số tỉnh) có $$6$$ kí tự: vị trí đầu là $$1$$ trong $$26$$ chữ cái tiếng Anh, vị trí thứ hai là chữ số thuộc $$\{1; 2; \dots; 9\}$$, bốn vị trí tiếp theo thuộc $$\{0; 1; \dots; 9\}$$. Có nhiều nhất bao nhiêu biển số khác nhau?*

**Lời giải.** Giả sử biển số là $$a_1a_2a_3a_4a_5a_6$$. Có $$26$$ cách chọn $$a_1$$, $$9$$ cách chọn $$a_2$$, và $$10$$ cách chọn cho mỗi vị trí $$a_3, a_4, a_5, a_6$$. Theo quy tắc nhân có $$26 \cdot 9 \cdot 10^4 = 2\,340\,000$$ biển số xe.

### 2.3. Phương pháp buộc phần tử

**Thí dụ.** *Một tổ có $$10$$ bạn, trong đó có Hà Anh và Gia Lan, xếp thành một hàng dọc sao cho hai bạn luôn đứng cạnh nhau. Có bao nhiêu cách xếp?*

- *Cách 1:* Buộc Hà Anh và Gia Lan thành $$1$$ phần tử (có $$2!$$ cách đổi chỗ), xếp cùng $$8$$ bạn còn lại thành $$9$$ đối tượng có $$9!$$ cách. Tổng số cách: $$2! \cdot 9!$$.
- *Cách 2:* Xếp $$8$$ bạn kia có $$8!$$ cách, tạo $$9$$ khoảng trống, chọn $$1$$ khoảng trống xếp cặp Hà Anh – Gia Lan (có $$9 \cdot 2$$ cách). Tổng: $$8! \cdot 9 \cdot 2 = 2 \cdot 9!$$.

### 2.4. Phương pháp chọn trước xếp sau

**Thí dụ.** *Từ các chữ số $$\{1; 2; 3; 5; 6; 7; 8; 9\}$$ lập số tự nhiên có $$5$$ chữ số sao cho mỗi chữ số dùng tối đa $$2$$ lần. Có bao nhiêu số?*

- TH1 (không lặp): $$A_8^5 = 6\,720$$ số.
- TH2 (có $$1$$ chữ số lặp $$2$$ lần): $$C_8^4 \cdot C_4^1 \cdot \dfrac{5!}{2!} = 16\,800$$ số.
- TH3 (có $$2$$ chữ số lặp $$2$$ lần): $$C_8^3 \cdot C_3^2 \cdot \dfrac{5!}{2!\,2!} = 5\,040$$ số.

Tổng cộng có $$6\,720 + 16\,800 + 5\,040 = 28\,560$$ số.

### 2.5. Phương pháp đếm loại trừ

**Thí dụ.** *Chọn đoàn đại biểu $$4$$ học sinh từ $$5$$ nam và $$4$$ nữ sao cho có ít nhất $$1$$ nam và ít nhất $$1$$ nữ.*

Chọn $$4$$ bạn bất kì có $$C_9^4 = 126$$ cách. Chọn toàn nam hoặc toàn nữ có $$C_5^4 + C_4^4 = 6$$ cách. Số cách thỏa mãn: $$126 - 6 = 120$$ cách.

### 2.6. Phương pháp tạo vách ngăn

**Thí dụ.** *Có bao nhiêu số tự nhiên có $$10$$ chữ số đôi một khác nhau, trong đó $$1, 2, 3, 4, 5, 6$$ xếp tăng dần từ trái sang phải và chữ số $$7$$ luôn đứng trước chữ số $$6$$?*

**Lời giải.**
- Bước 1: Xếp $$1, 2, 3, 4, 5, 6$$ tăng dần có $$1$$ cách, tạo $$6$$ vách ngăn và $$7$$ vị trí trống.
- Bước 2: Chữ số $$7$$ đứng trước $$6$$ nên không đặt vào vị trí ngoài cùng bên phải, có $$C_6^1$$ cách.
- Bước 3: Sau khi xếp $$7$$ có $$8$$ vị trí trống, xếp $$8$$ có $$C_8^1$$ cách.
- Bước 4: Xếp $$9$$ có $$C_9^1$$ cách.
- Bước 5: Xếp $$0$$ (không đứng đầu) có $$C_9^1$$ cách.

Tổng số các số thỏa mãn là $$C_6^1 \cdot C_8^1 \cdot C_9^1 \cdot C_9^1 = 3\,888$$ số.

### 2.7. Phương pháp đặt biến

**Thí dụ.** *Một giáo viên chuẩn bị $$7$$ cuốn sách Toán, $$9$$ cuốn sách Lí và $$8$$ cuốn sách Hóa để thưởng cho $$12$$ học sinh, mỗi học sinh nhận $$2$$ cuốn sách khác môn. Có bao nhiêu cách chia?*

**Lời giải.** Gọi $$x, y, z$$ lần lượt là số học sinh nhận cặp (Toán; Lí), (Toán; Hóa), (Lí; Hóa). Ta có hệ:

$$\begin{cases} x + y + z = 12 \\ x + y = 7 \\ x + z = 9 \\ y + z = 8 \end{cases} \Leftrightarrow \begin{cases} x = 4 \\ y = 3 \\ z = 5. \end{cases}$$

Số cách chia là $$C_{12}^4 \cdot C_8^3 \cdot C_5^5 = 27\,720$$ cách.

### 2.8. Vận dụng nhiều cách giải

**Thí dụ.** *Có bao nhiêu cách sắp xếp các kí tự trong từ `THANHCONG` sao cho $$2$$ kí tự giống nhau không đứng cạnh nhau?*

- *Cách 1 (Vách ngăn):*
  - TH1 (H không đứng giữa hai chữ N): Xếp $$5$$ kí tự khác nhau ($$5!$$), chèn $$2$$ chữ N ($$C_6^2$$), chèn $$2$$ chữ H ($$C_8^2$$), được $$5! \cdot C_6^2 \cdot C_8^2 = 50\,400$$.
  - TH2 (H đứng giữa hai chữ N): Coi `NHN` như một khối với $$5$$ kí tự khác ($$6!$$), chèn chữ H còn lại vào $$7$$ khoảng trống còn lại ($$7$$ cách), được $$7! = 5\,040$$.
  - Tổng: $$50\,400 + 5\,040 = 55\,440$$ cách.
- *Cách 2 (Loại trừ + vị trí):* $$9\cdot 8\cdot 7\cdot 6\cdot 5\cdot 6 - (2\cdot 8\cdot 7\cdot 6\cdot 5\cdot 4\cdot 3 - 7!) = 55\,440$$ cách.
- *Cách 3 (Loại trừ + buộc phần tử):* $$\dfrac{9!}{2!\,2!} - \left(\dfrac{8!}{2!} + \dfrac{8!}{2!} - 7!\right) = 55\,440$$ cách.

### 2.9. Bài tập tự luyện

1. Giải lại bài toán ví dụ mục 2.6 bằng phương pháp chọn vị trí.
2. Có bao nhiêu cách sắp xếp các kí tự trong từ "THÀNH TÀI" sao cho $$2$$ kí tự giống nhau không đứng cạnh nhau? *(Đáp số: $$32\,040$$).*
3. Có thể lập được bao nhiêu số tự nhiên có $$6$$ chữ số đôi một khác nhau mà trong đó hai số chẵn không thể đứng cạnh nhau? *(Đáp số: $$11\,340$$).*
