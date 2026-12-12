---
layout: thtt_article
title: "Về sử dụng một công thức tính diện tích tứ giác trong các sách toán cổ"
slug: "05-cong-thuc-tinh-dien-tich-tu-giac-trong-cac-sach-toan-co"
section: "Lịch sử Toán học"
author: "Tạ Duy Phượng (Viện Toán học Việt Nam) – Mai Văn Thu (Học viên Cao học, ĐH Hồng Đức)"
issue: 502
month: "04"
year: 2019
magazine_pages: "11–13"
lang: vi
permalink: /thtt/502/05-cong-thuc-tinh-dien-tich-tu-giac-trong-cac-sach-toan-co/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/photos/sec-lich-su-toan.webp' | relative_url }}" alt="Chuyên mục Lịch sử Toán học">
</figure>

### 1. Mở đầu

Một tam giác hoàn toàn được xác định (dựng được, tính toán được mọi yếu tố), nếu biết ba yếu tố độc lập (thí dụ, ba cạnh $a, b, c\ldots$). Để một tứ giác được hoàn toàn xác định, ta phải biết năm yếu tố (thí dụ, biết độ dài bốn cạnh và một đường chéo,$\ldots$).

Để tính diện tích tam giác khi biết ba cạnh, ta có *Hệ thức Heron*:
$$S = \sqrt{p(p - a)(p - b)(p - c)} \quad \text{với } p = \frac{a + b + c}{2}.$$

Để tính diện tích tứ giác, ta có *công thức Bretschneider* (1842):
$$S = \sqrt{(p - a)(p - b)(p - c)(p - d) - abcd\cos^2\!\left(\frac{A + C}{2}\right)},$$
trong đó $a, b, c, d$ là độ dài bốn cạnh, $p = \frac{a + b + c + d}{2}$ là nửa chu vi, $S$ là diện tích, $A$ và $C$ là số đo góc $A$ và góc $C$ của tứ giác.

- **Nhận xét 1.** Vì tổng các góc trong một tứ giác bằng $360^\circ$ nên công thức trên không thay đổi nếu thay $A + C$ bằng $B + D$.
- **Nhận xét 2.** Công thức Bretschneider là mở rộng của hệ thức Heron khi $ABCD$ là tứ giác nội tiếp ($A + C = 180^\circ$): $S = \sqrt{(p - a)(p - b)(p - c)(p - d)}$ (công thức Brahmagupta).
- **Nhận xét 3.** Công thức Bretschneider là mở rộng của hệ thức Heron nếu coi tam giác là tứ giác đặc biệt khi độ dài cạnh $d = 0$ (đỉnh $D$ trùng với đỉnh $A$).
- **Nhận xét 4.** Công thức Bretschneider chính xác nhưng khá cồng kềnh. Liệu có công thức đánh giá trên diện tích tứ giác qua bốn cạnh không? Xét bài toán sau.

---

### Bài 1 *(Olympic Moscow lần thứ 16, 1953, Lớp 8, vòng II)*
*Cho $a, b, c, d$ là các cạnh liên tiếp và $S$ là diện tích của một tứ giác. Chứng minh rằng:*
$$S \le \frac{a + c}{2} \cdot \frac{b + d}{2}.$$

**Chứng minh.** Có thể giả thiết $ABCD$ là tứ giác lồi vì nếu $ABCD$ là tứ giác lõm thì ta có $S_{ABCD} \le S_{ABC'D}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/figures/fig-05-h1.svg' | relative_url }}" alt="Tứ giác lõm ABCD và tứ giác lồi ABC'D">
</figure>

Đặt các cạnh $AB, BC, CD, DA$ tương ứng là $a, b, c, d$; các đường cao hạ từ đỉnh $A$ xuống các cạnh $b, c$ là $h_b, h_c$. Ta có:
$$S = S_{ABC} + S_{ACD} = \frac{1}{2}bh_b + \frac{1}{2}ch_c \le \frac{1}{2}(ba + cd).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/figures/fig-05-h2.svg' | relative_url }}" alt="Tứ giác lồi ABCD với đường cao hb, hc từ A">
</figure>

Kí hiệu các đường cao hạ từ đỉnh $B$ xuống các cạnh $c, d$ là $h_{c'}, h_d$. Ta có:
$$S = S_{ABD} + S_{CBD} = \frac{1}{2}dh_d + \frac{1}{2}ch_{c'} \le \frac{1}{2}(da + cb).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/502/figures/fig-05-h3.svg' | relative_url }}" alt="Tứ giác lồi ABCD với đường cao hd, hc' từ B">
</figure>

Suy ra $2S \le \frac{1}{2}(ba + cd) + \frac{1}{2}(da + cb)$, hay:
$$S \le \frac{a + c}{2} \cdot \frac{b + d}{2}. \quad (1)$$

**Nhận xét 5.** Dấu bằng trong công thức $(1)$ xảy ra khi và chỉ khi tất cả bốn đường cao $h_b, h_c, h_{c'}, h_d$ trùng với các cạnh tứ giác hay $ABCD$ là hình chữ nhật.

Một điều đáng ngạc nhiên là công thức tính diện tích tứ giác sai:
$$S = \frac{a + c}{2} \cdot \frac{b + d}{2} = \frac{1}{4}(a + c)(b + d) \quad (2)$$
đã được sử dụng để tính diện tích trong thực tế ở khá nhiều nơi trên thế giới trong suốt hơn 3000 năm (từ thời Babilon, 1600 năm trước Công nguyên đến tận thế kỉ thứ 19 ở Việt Nam).

Công thức $(2)$ tính diện tích tứ giác có thể tìm thấy trong *Rhind Papyrus* (giấy cói) vào khoảng 1550 trước Công nguyên, trong các hình vẽ trong ngôi đền Thần Horus tại Edfu (Ai Cập) vào khoảng 100 năm trước Công nguyên, trong cuốn sách *Brāhmasphuṭasiddhānta* của nhà toán học Brahmagupta (Ấn Độ, viết năm 628) và trong nhiều tài liệu khác.

---

### Các bài toán trong sách toán cổ

**Bài 2** *(Brahmagupta, [1], trang 242).* *Một tứ giác có các cạnh với độ dài $25, 25, 25, 39$. Diện tích tứ giác theo $(2)$ là $S = \frac{25 + 25}{2} \times \frac{25 + 39}{2} = 800$.*

*Lời bình.* Diện tích chỉ là "gần đúng thô — gross area", vì tứ giác chưa hoàn toàn được xác định.

**Bài 3.** *Một hình bình hành có các cạnh với độ dài $20, 5, 20, 5$. Khoảng cách giữa hai cạnh có độ dài $20$ là $4$. Tính sai số giữa diện tích thực của hình bình hành và diện tích tính theo $(2)$.*

*Lời giải.* Diện tích thực của hình bình hành bằng $S = 20 \times 4 = 80$ (đvdt). Diện tích tính theo công thức $(2)$ là $S' = \frac{20 + 20}{2} \times \frac{5 + 5}{2} = 100$ (đvdt). Sai số lên đến $(100 - 80)\% = 20\%$, bằng $\frac{1}{5}$ diện tích chính xác.

Công thức $(2)$ cũng đã được sử dụng trong các sách toán của Trung Hoa và Việt Nam, từ *Toán pháp đại thành* của Lương Thế Vinh cuối thế kỉ XV đến *Ý Trai toán pháp nhất đắc lục* của Nguyễn Hữu Thận hoàn thành năm 1829 và một số sách khác.

**Bài 4** *(Toán pháp đại thành, trang 44a, [7]).* *Có một thửa ruộng Đông – Tây cộng lại được $8$ trượng $4$ xích, Nam – Bắc cộng lại được $27$ trượng $6$ xích. Hỏi diện tích thửa ruộng là bao nhiêu?*

*Đáp số:* $2$ sào $8$ xích $6$ thốn $4$ phân.

*Lời giải.* Đổi đơn vị: $1\text{ cao (1 sào dài)} = 15\text{ xích (thước)}$; $1\text{ trượng} = 10\text{ xích}$; $1\text{ xích} = 10\text{ thốn}$; $1\text{ thốn} = 10\text{ phân}$; $1\text{ phân} = 10\text{ li}$; $1\text{ li} = 10\text{ hào}$; $1\text{ xích} = 0{,}4\text{ m}$; $1\text{ sào} = 15\text{ xích (vuông)}$ hay $1\text{ xích (vuông)} = 24\text{ m}^2$.

Áp dụng: $8\text{ trượng } 4\text{ xích} = 84\text{ xích} = 33{,}6\text{ m}$; $27\text{ trượng } 6\text{ xích} = 276\text{ xích} = 110{,}4\text{ m}$. Theo công thức $(2)$:
$$S = \frac{a + c}{2} \times \frac{b + d}{2} = \frac{33{,}6}{2} \times \frac{110{,}4}{2} = 927{,}36\text{ m}^2 = 2 \times 360 + 8 \times 24 + 6 \times 2{,}4 + 4 \times 0{,}24\text{ (m}^2) = 2\text{ sào } 8\text{ xích } 6\text{ thốn } 4\text{ phân}.$$

**Bài 5** *(Toán pháp đại thành, [7], trang 45a).* *Có một thửa ruộng Đông – Tây cộng lại được $100$ trượng $5$ xích, Nam – Bắc cộng lại được $87$ trượng $8$ xích. Hỏi thửa ruộng có diện tích bao nhiêu?*

*Lời giải.* $100\text{ trượng } 5\text{ xích} = 1005\text{ xích} = 402\text{ m}$; $87\text{ trượng } 8\text{ xích} = 878\text{ xích} = 351{,}2\text{ m}$. Theo công thức $(2)$:
$$S = \frac{402}{2} \times \frac{351{,}2}{2} = 35295{,}6\text{ m}^2 = 9 \times 3600 + 8 \times 360 + 6 \times 2{,}4 + 5 \times 0{,}24\text{ (m}^2) = 9\text{ mẫu } 8\text{ sào } 6\text{ thốn } 5\text{ phân}.$$

*Nhận xét.* A. Volkov trong [3] có nhắc đến Lương Thế Vinh đã sử dụng công thức $(2)$ để tính diện tích tứ giác, nhưng Ông không giải thích qua tính toán cụ thể như trên.

**Bài 6** *(Toán điền trừ cửu pháp, [6], trang 5a).* *Tìm diện tích ruộng biết đông dài $15$ cao $8$ xích $7$ thốn, nam dài $14$ cao $3$ xích $1$ thốn, tây dài $14$ cao $5$ xích $3$ thốn, bắc dài $14$ cao $4$ xích $2$ thốn.*

*Đáp số:* $2$ mẫu $1$ cao $4$ xích $7$ thốn $6$ phân.

*Lời giải.* Đổi đơn vị: Đông $= 233\text{ xích } 7\text{ thốn} = 93{,}48\text{ m}$; Tây $= 215\text{ xích } 3\text{ thốn} = 86{,}12\text{ m}$; Nam $= 213\text{ xích } 1\text{ thốn} = 85{,}24\text{ m}$; Bắc $= 214\text{ xích } 2\text{ thốn} = 85{,}68\text{ m}$.
$$S = \frac{93{,}48 + 86{,}12}{2} \times \frac{85{,}24 + 85{,}68}{2} = 7674{,}308\text{ m}^2 = 2\text{ mẫu } 1\text{ cao } 4\text{ xích } 7\text{ thốn } 6\text{ phân}.$$

**Bài 7** *(Ý Trai toán pháp nhất đắc lục, [5], Quyển 2).* *Cho một thửa ruộng, đông dài $17$ sào $2$ xích, tây dài $16$ sào $2$ xích, nam rộng $15$ sào $7$ xích, bắc rộng $14$ sào $7$ xích, hỏi thực điền là bao nhiêu?*

*Lời giải.* $a + c = 33\text{ sào } 4\text{ xích} = 499\text{ xích} = 199{,}6\text{ m}$; $b + d = 29\text{ sào } 14\text{ xích} = 449\text{ xích} = 179{,}6\text{ m}$.
$$S = \frac{199{,}6}{2} \times \frac{179{,}6}{2} = 8962{,}04\text{ m}^2 = 2\text{ mẫu } 4\text{ sào } 13\text{ xích } 4\text{ thốn } 1\text{ phân } 8\text{ li}.$$

**Bài 8** *(Toán điền trừ cửu pháp, [6], trang 5b).* *Tính diện tích thửa ruộng biết Đông $35$ trượng $2$ xích, Nam $12$ trượng $4$ xích, Tây $36$ trượng $3$ xích, Bắc $12$ trượng $4$ xích.*

*Lời giải.* Đông $+$ Tây $= 715\text{ xích} = 286\text{ m}$; Nam $+$ Bắc $= 248\text{ xích} = 99{,}2\text{ m}$.
$$S = \frac{286 \times 99{,}2}{4} = 7092{,}8\text{ m}^2 = 1\text{ mẫu } 9\text{ sào } 10\text{ xích } 5\text{ thốn } 3\text{ phân } 3\text{ li } 3\text{ hào}.$$

*Nhận xét.* Sử dụng công thức $(2)$ tính diện tích sai dẫn đến tính thể tích sai. Ví dụ:

**Bài 9** *(Đại thành toán học chỉ minh, [4], trang 7b).* *Nay có đất ruộng, đông dài $5$ trượng $3$ thước, tây dài $6$ trượng $3$ thước, nam dài $7$ trượng, bắc dài $8$ trượng, khơi sâu $2$ thước. Tính đất bao nhiêu phương (khối)?*

*Lời giải.* Sử dụng công thức $(2)$ ta được:
$$V = S_d \times h = \frac{53 + 63}{2} \times \frac{70 + 80}{2} \times 2 = 58 \times 75 \times 2 = 8700\text{ thước khối} = 87\text{ phương (khối)}.$$

**Lời bình.** Toán học thời cổ (từ Babilon, Ai Cập) đến thời Trung đại (Trung Hoa và Việt Nam) thường được gọi là *toán học kinh nghiệm* (*empirical mathematics*). Nhiều công thức (như công thức $(2)$) được xây dựng từ kinh nghiệm đo đạc thực tế và được sử dụng mà không hề có chứng minh. Tuy nhiên, với sự phát triển của toán học, không thể áp dụng một công thức mà không có chứng minh chặt chẽ. Việc giải quyết mối quan hệ và tỉ lệ thời lượng giữa *toán học kinh nghiệm* và *toán học lôgic* trong giảng dạy toán học cần được quan tâm thỏa đáng trong chương trình và nội dung giảng dạy mới.

---

### Tài liệu dẫn
1. Cal B. Boyer, *A History of Mathematics*, John Wiley and Sons, Inc., New York, 1968.
2. David M. Burton, *The History of Mathematics: Introduction*, Seventh Edition, McGraw Hill, 2011.
3. Alexei Volkov, *On the origins of the "Toan phap dai thanh"*, in *Proceedings of International Conference From China to Paris: 2000 years transmission of mathematical ideas*, Franz Steiner Verlag, Stuttgart, 2002, pp. 369–410.
4. Phạm Gia Ki (范嘉紀), *Đại thành toán học chỉ minh* (大成算學指明), Thư viện Hán Nôm, Kí hiệu: A. 1555.
5. Nguyễn Hữu Thận (阮有慎), *Ý Trai toán pháp nhất đắc lục* (意齋算法一得錄), Thư viện Hán Nôm, Kí hiệu: A. 1336.
6. *Toán điền trừ cửu pháp* (算田除九法, không rõ tác giả), Thư viện Hán Nôm, Kí hiệu: VHb. 50.
7. Lương Thế Vinh (梁世榮), *Toán pháp đại thành* (算法大成), Thư viện Hán Nôm, Kí hiệu: A. 2931.
