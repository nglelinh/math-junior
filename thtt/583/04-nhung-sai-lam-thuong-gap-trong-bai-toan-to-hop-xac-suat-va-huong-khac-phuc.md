---
layout: thtt_article
title: "Những sai lầm thường gặp trong bài toán tổ hợp – xác suất và hướng khắc phục"
slug: "nhung-sai-lam-thuong-gap-trong-bai-toan-to-hop-xac-suat-va-huong-khac-phuc"
section: "Diễn đàn Dạy học Toán"
author: "Nguyễn Thanh Hải (GV THPT Triệu Sơn 4, Thanh Hoá)"
issue: 583
month: 1
year: 2026
magazine_pages: "11–18"
pages: "11–18"
lang: vi
permalink: /thtt/583/nhung-sai-lam-thuong-gap-trong-bai-toan-to-hop-xac-suat-va-huong-khac-phuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn Dạy học Toán">
</figure>

Nhằm nhận diện những sai lầm phổ biến mà học sinh thường mắc phải khi giải các bài toán thuộc chuyên đề tổ hợp – xác suất, việc chỉ ra cho các em biết mình đếm sai còn quý hơn cả việc cung cấp lời giải, bởi điều đó giúp các em hiểu bản chất vấn đề và tránh lặp lại lỗi tư duy tương tự. Từ đó, bài viết đề xuất những phương án khắc phục hiệu quả, góp phần nâng cao tư duy lôgic và độ chính xác trong giải toán.

**Bài 1.** *Có bao nhiêu cách chia $$4$$ bạn học sinh vào hai tổ là tổ 1 và tổ 2 sao cho:*
a) *Một tổ nhận $$3$$ học sinh và một tổ nhận $$1$$ học sinh.*
b) *Mỗi tổ đều nhận $$2$$ học sinh.*

*Lời giải của bạn Tý:*
a) Chọn $$3$$ học sinh từ $$4$$ học sinh và chọn $$1$$ tổ từ $$2$$ tổ để nhận $$3$$ học sinh này, có $$C_4^3 \cdot C_2^1 = 8$$ cách. Tổ còn lại nhận $$1$$ học sinh còn lại, có $$1$$ cách. Theo quy tắc nhân có $$8 \cdot 1 = 8$$ cách.
b) Chọn $$2$$ học sinh từ $$4$$ học sinh và chọn $$1$$ tổ từ $$2$$ tổ để nhận $$2$$ học sinh này, có $$C_4^2 \cdot C_2^1 = 12$$ cách. Tổ còn lại nhận $$2$$ học sinh còn lại, có $$1$$ cách. Theo quy tắc nhân có $$12 \cdot 1 = 12$$ cách.

*Nhận xét:* Giả sử $$4$$ học sinh là $$A, B, C, D$$. Liệt kê các trường hợp:

- **Câu a)** ($$8$$ cách): $$(ABC, D)$$, $$(D, ABC)$$, $$(BCD, A)$$, $$(A, BCD)$$, $$(CDA, B)$$, $$(B, CDA)$$, $$(DAB, C)$$, $$(C, DAB)$$.
- **Câu b)** ($$6$$ cách): $$(AB, CD)$$, $$(CD, AB)$$, $$(AC, BD)$$, $$(BD, AC)$$, $$(DA, BC)$$, $$(BC, DA)$$.

*Phân tích lỗi sai:* Ở câu b), khi chọn $$2$$ học sinh $$AB$$ rồi chọn tổ 1 cho $$AB$$ (tổ 2 nhận $$CD$$), kết quả trùng với trường hợp chọn $$2$$ học sinh $$CD$$ rồi chọn tổ 2 cho $$CD$$ (tổ 1 nhận $$AB$$). Do hai tổ nhận số học sinh như nhau nên mỗi cách chia bị đếm lặp $$2$$ lần.

*Lời giải đúng (câu b):* Chọn $$2$$ học sinh cho tổ 1 có $$C_4^2 = 6$$ cách; tổ 2 nhận $$2$$ học sinh còn lại có $$1$$ cách. Vậy có $$6 \cdot 1 = 6$$ cách.

**Bài 2.** *Có bao nhiêu cách trao hết $$6$$ món quà khác nhau cho $$3$$ người, mà người nào cũng nhận được ít nhất một món quà.*

*Lời giải của bạn Tý:* Chia $$3$$ trường hợp: (1) $$(1, 2, 3)$$: $$C_6^1 \cdot C_3^1 \cdot C_5^2 \cdot C_2^1$$; (2) $$(4, 1, 1)$$: $$C_6^4 \cdot C_3^1 \cdot C_2^1$$; (3) $$(2, 2, 2)$$: $$C_6^2 \cdot C_3^1 \cdot C_4^2 \cdot C_2^1$$. Tổng cộng $$990$$ cách.

*Phân tích lỗi sai:* Ở trường hợp 3, mắc lỗi đếm lặp khi chia quà cho những người nhận số quà bằng nhau; chỉ cần lần lượt phát quà cho từng người cố định.

*Lời giải 1:*
- Trường hợp 1 ($$1, 2, 3$$ món): $$3! \cdot C_6^1 \cdot C_5^2 \cdot C_3^3 = 360$$ cách.
- Trường hợp 2 ($$4, 1, 1$$ món): $$C_6^4 \cdot C_3^1 \cdot C_2^1 = 90$$ cách.
- Trường hợp 3 ($$2, 2, 2$$ món): $$C_6^2 \cdot C_4^2 \cdot C_2^2 = 90$$ cách.

Tổng cộng có $$360 + 90 + 90 = 540$$ cách.

*Lời giải 2:* Mỗi món quà có $$3$$ lựa chọn người nhận nên có $$3^6$$ cách. Số cách có đúng $$1$$ người không nhận quà là $$3(2^6 - 2)$$; số cách có đúng $$2$$ người không nhận quà là $$3$$. Vậy số cách thỏa mãn là $$3^6 - 3(2^6 - 2) - 3 = 540$$ cách.

**Bài 3.** *Một trường THPT có $$8$$ lớp 10, mỗi lớp cử $$2$$ học sinh đi dự buổi họp của đoàn trường. Ban tổ chức cần chọn ra $$4$$ học sinh từ $$16$$ học sinh khối 10 vào đội thanh niên xung kích. Hỏi có bao nhiêu cách chọn sao cho trong $$4$$ học sinh được chọn có đúng $$2$$ học sinh cùng lớp?*

*Lời giải của bạn Tý:* Chọn $$2$$ học sinh cùng lớp có $$C_8^1 = 8$$ cách; chọn học sinh thứ ba có $$14$$ cách; chọn học sinh thứ tư khác lớp với học sinh thứ ba có $$12$$ cách. Kết quả $$8 \cdot 14 \cdot 12 = 1344$$ cách.

*Phân tích lỗi sai:* Đếm lặp $$2$$ lần thứ tự giữa học sinh thứ ba và thứ tư vì hai học sinh này không phân biệt vai trò.

*Lời giải 1:* Chọn $$2$$ học sinh cùng lớp có $$C_8^1$$ cách. Chọn $$2$$ học sinh khác lớp từ $$14$$ học sinh còn lại có $$C_{14}^2 - 7$$ cách. Vậy có $$C_8^1(C_{14}^2 - 7) = 672$$ cách.

*Lời giải 2:* Chọn $$2$$ học sinh cùng lớp có $$C_8^1$$ cách; chọn $$2$$ lớp từ $$7$$ lớp còn lại có $$C_7^2$$ cách, mỗi lớp chọn $$1$$ học sinh có $$2 \cdot 2$$ cách. Vậy có $$C_8^1 \cdot C_7^2 \cdot 2 \cdot 2 = 672$$ cách.

**Bài 4.** *Có $$2$$ cặp vợ chồng và $$4$$ đứa con đi chơi cùng nhau. Có bao nhiêu cách xếp $$8$$ người này thành một hàng để chụp ảnh lưu niệm sao cho $$2$$ bà vợ cũng như $$2$$ ông chồng không đứng cạnh nhau.*

*Lời giải của bạn Tý:* Xếp $$4$$ đứa con ($$4!$$ cách), chọn $$2$$ trong $$5$$ khoảng trống xếp $$2$$ bà vợ ($$A_5^2$$ cách), rồi chọn $$2$$ trong $$7$$ khoảng trống xếp $$2$$ ông chồng ($$A_7^2$$ cách), được $$4! A_5^2 A_7^2 = 20160$$ cách.

*Phân tích lỗi sai:* Bỏ sót trường hợp $$2$$ bà vợ ban đầu đứng cạnh nhau (giữa chúng không có đứa con nào) nhưng sau đó ở bước 3 có $$1$$ ông chồng chen vào giữa.

*Lời giải 1:*
- Trường hợp 1 (giữa $$2$$ bà vợ có ít nhất $$1$$ người con): $$4! A_5^2 A_7^2 = 20160$$ cách.
- Trường hợp 2 (giữa $$2$$ bà vợ có đúng $$1$$ ông chồng): chọn $$1$$ ông chồng và xếp vào giữa $$2$$ bà vợ có $$2 \cdot 2 = 4$$ cách; coi bộ ba này là $$1$$ phần tử xếp cùng $$5$$ người còn lại có $$6!$$ cách, suy ra $$4 \cdot 6! = 2880$$ cách.

Tổng cộng có $$20160 + 2880 = 23040$$ cách.

*Lời giải 2 (Bù trừ):* Xếp bất kỳ có $$8!$$ cách; $$2$$ bà vợ cạnh nhau có $$2! 7!$$ cách; $$2$$ ông chồng cạnh nhau có $$2! 7!$$ cách; cả $$2$$ bà vợ cạnh nhau và $$2$$ ông chồng cạnh nhau có $$2! 2! 6!$$ cách. Vậy số cách thỏa mãn là $$8! - 2! 7! - 2! 7! + 2! 2! 6! = 23040$$ cách.

**Bài 5.** *Cho tập $$A = \{\text{M}; \text{N}; \text{E}; \text{F}; \text{K}; \text{W}; \text{I}; \text{J}\}$$, có bao nhiêu cách viết thành hàng ngang một dãy gồm $$7$$ ký tự lấy từ tập $$A$$ sao cho trong dãy đó có $$3$$ ký tự liên tiếp là "WIN"?*

*Lời giải của bạn Tý:* Chọn $$3$$ ô liên tiếp trong $$7$$ ô để điền "WIN" có $$5$$ cách, $$4$$ ô còn lại mỗi ô có $$8$$ cách, suy ra $$5 \cdot 8^4 = 20480$$ cách.

*Phân tích lỗi sai:* Đếm trùng $$2$$ lần các dãy chứa tới $$2$$ bộ "WIN" (ví dụ `WINWIN*`, `WIN*WIN`, `*WINWIN`).

*Lời giải 1:* Có $$5 \cdot 8^4$$ cách điền như trên, trừ đi số dãy chứa $$2$$ bộ "WIN": có $$3$$ vị trí đặt $$2$$ bộ "WIN" và $$8$$ cách điền ô còn lại, tức $$3 \cdot 8 = 24$$ dãy. Số cách thỏa mãn là $$5 \cdot 8^4 - 24 = 20456$$.

*Lời giải 2 (Truy hồi):* Gọi $$S_n$$ là số dãy độ dài $$n$$ không chứa "WIN". Thêm $$1$$ ký tự vào cuối dãy độ dài $$n-1$$ có $$8 S_{n-1}$$ dãy, trừ đi $$S_{n-3}$$ dãy kết thúc bằng "WIN" mà trước đó không chứa "WIN". Suy ra $$S_n = 8 S_{n-1} - S_{n-3}$$ với $$S_0 = 1, S_1 = 8, S_2 = 8^2$$. Tính được $$S_7 = 2076696$$, vậy số cách thỏa mãn là $$8^7 - S_7 = 20456$$.

**Bài 6.** *Cho bảng ô vuông $$3 \times 3$$. Điền ngẫu nhiên các chữ số $$1; 2; 3; 4; 5; 6; 7; 8; 9$$ vào bảng, mỗi ô điền một số và mỗi số điền một lần. Tính xác suất để mỗi hàng cũng như mỗi cột bất kỳ đều chứa ít nhất một số chẵn.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art04-fig01.svg' | relative_url }}" alt="Bảng ô vuông 3x3 và các cấu hình điền số lẻ/chẵn">
</figure>

*Lời giải của bạn Tý:* Số cách điền tổng cộng là $$9!$$. Chọn $$1$$ hàng hoặc $$1$$ cột chứa toàn số lẻ ($$6$$ cách), điền $$3$$ số lẻ ($$A_5^3$$ cách), điền $$6$$ số còn lại ($$6!$$ cách), rồi lấy phần bù $$P = \dfrac{9! - 6 A_5^3 6!}{9!} = \dfrac{2}{7}$$.

*Phân tích lỗi sai:* Đếm lặp trường hợp có đồng thời $$1$$ hàng và $$1$$ cột chứa toàn số lẻ (cần $$5$$ số lẻ, vừa đủ).

*Lời giải 1 (Bổ sung lời giải của Tý):* Số cách có đồng thời $$1$$ hàng và $$1$$ cột chứa toàn số lẻ là $$3 \cdot 3 \cdot 5! \cdot 4!$$. Vậy:

$$P = \frac{9! - (6 A_5^3 \cdot 6! - 3 \cdot 3 \cdot 5! \cdot 4!)}{9!} = \frac{5}{14}.$$

*Lời giải của bạn Tèo:* Chọn lần lượt $$1$$ ô ở cột 1 ($$3$$ cách), $$1$$ ô ở cột 2 ($$2$$ cách), $$1$$ ô ở cột 3 ($$1$$ cách) ở các hàng khác nhau để điền $$3$$ số chẵn ($$A_4^3$$ cách), rồi điền $$6$$ số còn lại ($$6!$$ cách), được $$P = \dfrac{3 \cdot 2 \cdot 1 \cdot A_4^3 \cdot 6!}{9!} = \dfrac{2}{7}$$.

*Phân tích lỗi sai:* Bỏ sót trường hợp $$4$$ số chẵn nằm ở $$4$$ ô tạo bởi $$2$$ hàng và $$2$$ cột khác nhau (tức bỏ đi $$1$$ hàng và $$1$$ cột giao nhau, chọn $$4$$ ô còn lại không có bộ $$3$$ ô nằm ở $$3$$ hàng và $$3$$ cột phân biệt).

*Lời giải 2 (Bổ sung lời giải của Tèo):* Chọn $$1$$ hàng và $$1$$ cột ($$3 \cdot 3 = 9$$ cách), chọn $$4$$ ô thuộc hàng đó và cột đó bỏ đi ô giao nhau để điền $$4$$ số chẵn ($$4!$$ cách), $$5$$ số lẻ còn lại ($$5!$$ cách). Vậy:

$$P = \frac{3 \cdot 2 \cdot 1 \cdot A_4^3 \cdot 6! + 9 \cdot 4! \cdot 5!}{9!} = \frac{5}{14}.$$

*Lời giải 3:* Quy về xác suất tô ngẫu nhiên $$4$$ ô từ bảng $$9$$ ô sao cho hàng nào, cột nào cũng có ô được tô. Chọn $$1$$ cột tô $$2$$ ô có $$C_3^2 \cdot C_3^1 = 9$$ cách. Hai cột còn lại mỗi cột chọn $$1$$ ô có $$3 \cdot 3 = 9$$ cách, trừ $$2 \cdot 2 = 4$$ cách làm trống một hàng còn $$5$$ cách. Vậy $$P = \dfrac{9 \cdot 5}{C_9^4} = \dfrac{5}{14}$$.

**Bài 7.** *Có $$2$$ học sinh lớp 12A, $$3$$ học sinh lớp 12B và $$5$$ học sinh đến từ $$5$$ lớp khác nhau của khối 11. Xếp ngẫu nhiên vào $$10$$ ghế, kê thành $$2$$ hàng đối diện, mỗi hàng $$5$$ ghế. Tính xác suất để không có $$2$$ học sinh cùng lớp ngồi đối diện nhau.*

*Lời giải của bạn Tý:* Chia $$2$$ trường hợp: TH1 không có cặp 12A–12B nào đối diện ($$5! \cdot 5! \cdot 2^5$$ cách); TH2 có ít nhất $$1$$ học sinh 12A đối diện $$1$$ học sinh 12B ($$6 \cdot 6 \cdot 5 \cdot A_5^3 \cdot 2^3 \cdot 4!$$ cách), ra $$P = \dfrac{44}{63}$$.

*Phân tích lỗi sai:* Ở TH2 đã đếm lặp $$2$$ lần trường hợp cả $$2$$ học sinh 12A đều ngồi đối diện với $$2$$ học sinh 12B.

*Lời giải 1 (Khắc phục lời giải của Tý):* Số cách để cả $$2$$ học sinh 12A ngồi đối diện với $$2$$ học sinh 12B là $$6 \cdot A_5^2 \cdot 2^2 \cdot 6!$$. Suy ra:

$$P = \frac{5! \cdot 5! \cdot 2^5 + 6 \cdot 6 \cdot 5 \cdot A_5^3 \cdot 2^3 \cdot 4! - 6 \cdot A_5^2 \cdot 2^2 \cdot 6!}{10!} = \frac{38}{63}.$$

*Lời giải 2:* Xếp $$3$$ học sinh 12B tránh đối diện nhau có $$10 \cdot 8 \cdot 6$$ cách. Nếu $$A_1$$ ngồi đối diện $$1$$ học sinh 12B thì có $$3 \cdot 6$$ cách xếp $$2$$ học sinh 12A; nếu không thì có $$4 \cdot 5$$ cách. Xếp $$5$$ học sinh khối 11 có $$5!$$ cách. Vậy:

$$P = \frac{10 \cdot 8 \cdot 6 \cdot (3 \cdot 6 + 4 \cdot 5) \cdot 5!}{10!} = \frac{38}{63}.$$

*Lời giải 3:* Xếp $$2$$ học sinh 12A không đối diện có $$10 \cdot 8$$ cách. Xếp $$3$$ học sinh 12B vào $$8$$ ghế còn lại sao cho không đối diện có $$A_8^3 - C_3^2 \cdot 3 \cdot 2 \cdot 6$$ cách. Xếp $$5$$ học sinh khối 11 có $$5!$$ cách. Vậy:

$$P = \frac{10 \cdot 8 \cdot (A_8^3 - C_3^2 \cdot 3 \cdot 2 \cdot 6) \cdot 5!}{10!} = \frac{38}{63}.$$

*Lời giải 4 (Phần bù):* Xác suất $$2$$ học sinh 12A ngồi đối diện là $$\dfrac{1}{9}$$. Xác suất có $$2$$ học sinh 12B ngồi đối diện là $$3 \cdot \dfrac{1}{9} = \dfrac{1}{3}$$. Xác suất cả hai biến cố cùng xảy ra là $$\dfrac{1}{3} \cdot \dfrac{1}{7} = \dfrac{1}{21}$$. Do đó xác suất cần tìm là $$1 - \left(\dfrac{1}{9} + \dfrac{1}{3} - \dfrac{1}{21}\right) = 1 - \dfrac{25}{63} = \dfrac{38}{63}$$.

**Bài 8.** *Một robot giao hàng tự động xuất phát từ vị trí $$A$$ của một khu đô thị được quy hoạch ô bàn cờ $$4 \times 4$$ (như hình vẽ). Robot chỉ có thể di chuyển sang phải hoặc lên trên để đến vị trí $$B$$ (với xác suất như nhau mỗi khi có sự lựa chọn). Tính xác suất robot đi qua vị trí trung tâm $$C$$ trong hành trình.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art04-fig02.svg' | relative_url }}" alt="Lưới ô bàn cờ 4x4 từ A qua C đến B">
</figure>

*Lời giải của bạn Tý:* Coi mọi đường đi đều đồng khả năng, tính $$P(D) = \dfrac{(C_4^2)^2}{C_8^4} = \dfrac{18}{35}$$.

*Phân tích lỗi sai:* Các con đường không đồng khả năng vì khi chạm biên trên hoặc biên phải, robot chỉ còn $$1$$ hướng đi (xác suất $$1$$ thay vì $$\dfrac{1}{2}$$).

*Lời giải của bạn Tèo:* Tính $$P_1 = C_4^2 \cdot \dfrac{1}{2^4} = \dfrac{3}{8}$$ và cho rằng $$P_2 = C_4^2 \cdot \dfrac{1}{2^4} = \dfrac{3}{8}$$, suy ra $$P = P_1 P_2 = \dfrac{9}{64}$$.

*Phân tích lỗi sai:* $$P_1$$ đúng, nhưng $$P_2$$ sai vì từ $$C$$ đến $$B$$ có $$2$$ con đường xác suất $$\dfrac{1}{4}$$ và $$4$$ con đường xác suất $$\dfrac{1}{8}$$, tổng $$P_2 = \dfrac{1}{4} + \dfrac{1}{4} + 4 \cdot \dfrac{1}{8} = 1$$ (đương nhiên từ $$C$$ kiểu gì robot cũng đến $$B$$).

*Lời giải đúng:* Xác suất robot đi từ $$A$$ đến $$B$$ qua $$C$$ chính là xác suất đi từ $$A$$ đến $$C$$. Có $$C_4^2$$ con đường từ $$A$$ đến $$C$$, mỗi đường có xác suất $$\dfrac{1}{2^4}$$, vậy $$P = C_4^2 \cdot \dfrac{1}{2^4} = \dfrac{3}{8}$$.

**Bài 9.** *Cho hai hộp $$H_1$$ và $$H_2$$ giống nhau. Hộp $$H_1$$ chứa $$3$$ viên bi đỏ và $$2$$ viên bi xanh, hộp $$H_2$$ chứa $$2$$ viên bi đỏ và $$2$$ viên bi xanh. Chọn ngẫu nhiên một hộp rồi chọn ngẫu nhiên từ hộp đó một viên bi. Biết rằng viên bi chọn được có màu đỏ, tính xác suất để viên bi đó được lấy từ hộp $$H_1$$.*

*Lời giải của bạn Tý:* Tổng có $$5$$ viên bi đỏ, $$H_1$$ có $$3$$ viên nên kết quả là $$\dfrac{3}{5}$$.

*Phân tích lỗi sai:* Xác suất lấy một viên bi bất kỳ từ $$H_1$$ là $$\dfrac{1}{2} \cdot \dfrac{1}{5} = \dfrac{1}{10}$$, còn từ $$H_2$$ là $$\dfrac{1}{2} \cdot \dfrac{1}{4} = \dfrac{1}{8}$$, không đồng khả năng.

*Lời giải đúng:* Gọi $$H_1, H_2$$ là các biến cố chọn hộp $$H_1, H_2$$; $$X, Đ$$ là các biến cố lấy được bi xanh, bi đỏ. Ta có $$P(H_1) = P(H_2) = \dfrac{1}{2}$$, $$P(Đ \mid H_1) = \dfrac{3}{5}$$, $$P(Đ \mid H_2) = \dfrac{2}{4}$$. Theo công thức Bayes:

$$P(H_1 \mid Đ) = \frac{P(H_1) P(Đ \mid H_1)}{P(H_1) P(Đ \mid H_1) + P(H_2) P(Đ \mid H_2)} = \frac{\dfrac{1}{2} \cdot \dfrac{3}{5}}{\dfrac{1}{2} \cdot \dfrac{3}{5} + \dfrac{1}{2} \cdot \dfrac{2}{4}} = \frac{6}{11}.$$

## Bài tập củng cố

**Bài 1.** Kỳ thi của một trường gồm $$10$$ phòng thi, có $$7$$ học sinh của trường khác cùng đăng ký tham gia thi. Hỏi có bao nhiêu cách xếp $$7$$ em này vào các phòng thi sao cho một phòng có $$3$$ học sinh và hai phòng khác mỗi phòng có $$2$$ học sinh.

**Bài 2.** Một con kiến đang ở trên một đỉnh của khối tứ diện đều, con kiến chọn ngẫu nhiên một trong các cạnh tại đỉnh đó (với xác suất như nhau) và bò dọc theo cạnh đó đến đỉnh liền kề, mỗi cạnh bò trong $$1$$ phút. Tính xác suất để sau $$7$$ phút con kiến quay lại đỉnh ban đầu.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/583/figures/art04-fig03.svg' | relative_url }}" alt="Hình vẽ Bài 2 (Tứ diện đều) và Bài 5 (Ngôi sao 5 cánh)">
</figure>

**Bài 3.** Có $$7$$ học sinh gồm $$5$$ nam và $$2$$ nữ. Có bao nhiêu cách xếp $$7$$ em này vào $$4$$ lớp học sao cho mỗi lớp có ít nhất $$1$$ nam và $$2$$ em nữ luôn cùng một lớp.

**Bài 4.** Một nhóm gồm $$16$$ học sinh xếp ngẫu nhiên thành hàng ngang để chụp ảnh lưu niệm, có $$7$$ nam và $$9$$ nữ, trong các bạn nữ này có một cặp song sinh tên là Hoa và Hồng. Tính xác suất mà đứng giữa cặp song sinh này không có bạn nam nào.

**Bài 5.** Trong tiết học Mỹ thuật, bé An vẽ một ngôi sao $$5$$ cánh vào vở, rồi tô ngẫu nhiên $$5$$ cánh của ngôi sao đó từ $$6$$ hộp màu khác nhau, mỗi cánh chỉ tô một màu. Tính xác suất không có hai cánh kề nhau cùng màu.

**Bài 6.** Xung quanh một bờ hồ có $$20$$ cây cau vua, người ta muốn chặt bớt $$4$$ cây, hỏi có bao nhiêu cách chặt $$4$$ cây mà không có hai cây nào cạnh nhau.

**Bài 7.** Một hộp đựng $$6$$ bi xanh đánh số từ $$1$$ đến $$6$$, $$5$$ viên bi đỏ đánh số từ $$1$$ đến $$5$$ và $$4$$ viên bi vàng đánh số từ $$1$$ đến $$4$$. Có bao nhiêu cách chọn ra $$6$$ viên bi đủ cả ba màu và đôi một khác số.

**Bài 8.** Cho một bảng ô vuông $$3 \times 3$$. Điền ngẫu nhiên các số $$0, 1, 2, 3, 4, 5, 6, 7, 8, 9$$ vào bảng trên (mỗi ô điền một số và mỗi số điền không quá một lần). Tính xác suất để tổng các số trên mỗi hàng và mỗi cột đều là số lẻ.

**Bài 9.** Cho tam giác $$ABC$$, trên cạnh $$AC$$ lấy $$14$$ điểm phân biệt khác $$A, C$$ rồi nối chúng với $$B$$. Trên cạnh $$BC$$ lấy $$7$$ điểm phân biệt khác $$B, C$$ rồi nối chúng với $$A$$. Tính số tam giác trên hình.
