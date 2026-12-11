---
layout: thtt_article
title: "Suy luận hợp lí trong lời giải có vẻ thiếu tự nhiên"
slug: "02-suy-luan-hop-li-trong-loi-giai-co-ve-thieu-tu-nhien"
section: "Dành cho Trung học cơ sở"
author: "Vũ Đức Cảnh (D27C–CK1, Đại học An Ninh, Hà Nội)"
issue: 276
month: "06"
year: 2000
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/276/02-suy-luan-hop-li-trong-loi-giai-co-ve-thieu-tu-nhien/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/276/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Khi xem xét lời giải của một bài toán thường xuất hiện câu hỏi: Tại sao người ta lại nghĩ ra cách giải như vậy? Có những lời giải xem ra *thiếu tự nhiên*, có phải do sự may mắn trong quá trình tìm kiếm cách giải hay chúng bắt nguồn từ sự suy luận hợp lí trên cơ sở phân tích các giả thiết của bài toán. Sau đây là một vài ví dụ minh họa:

**Ví dụ 1** *(Bài T3/255).* *Cho các số dương $a, b, c$. Chứng minh rằng:*
$$\frac{5b^3 - a^3}{ab + 3b^2} + \frac{5c^3 - b^3}{bc + 3c^2} + \frac{5a^3 - c^3}{ca + 3a^2} \le a + b + c.$$

Dạng bất đẳng thức trong bài toán gợi ý ta thử dùng phương pháp đánh giá một hạng tử ở vế trái.

Căn cứ vào bậc của tử (bậc 3) và bậc của mẫu (bậc 2) ta có thể dự đoán, có một bất đẳng thức dạng:
$$\frac{5b^3 - a^3}{ab + 3b^2} \le xa + yb \qquad (1)$$
với mọi số dương $a, b$. Nếu vậy ta sẽ có 2 bất đẳng thức tương tự:
$$\frac{5c^3 - b^3}{bc + 3c^2} \le xb + yc \quad \text{và} \quad \frac{5a^3 - c^3}{ca + 3a^2} \le xc + ya.$$

Từ đó, cộng từng vế của 3 bất đẳng thức trên ta có vế phải là: $(x + y)(a + b + c)$. Nếu chọn được $x, y$ sao cho $x + y = 1$ và các bất đẳng trên đúng là bài toán giải quyết xong. Ta thế $y = 1 - x$ thì $(1)$ trở thành:
$$\frac{5b^3 - a^3}{ab + 3b^2} \le xa + (1 - x)b. \qquad (2)$$

Thử các giá trị đặc biệt của $a, b$ ta thấy có thể chọn $x = -1$ thì $(2)$ đúng và dự đoán:
$$\frac{5b^3 - a^3}{ab + 3b^2} \le 2b - a \qquad (3)$$
với mọi số dương $a, b$.

Việc chứng minh $(3)$ xin dành cho các bạn. Tất nhiên lời giải sẽ bắt đầu bởi một câu có vẻ thiếu tự nhiên: «Ta sẽ chứng minh bất đẳng thức $(3)$» (!).

Bằng cách suy nghĩ tương tự, có thể giải được bài toán: *«Cho các số dương $a, b, c$. Chứng minh rằng $\dfrac{a^2}{a + b} + \dfrac{b^2}{b + c} + \dfrac{c^2}{c + a} \ge \dfrac{a + b + c}{2}$»* nhờ việc tìm ra bất đẳng thức $\dfrac{a^2}{a + b} \ge \dfrac{3a - b}{4}$ (với $a, b > 0$).

**Ví dụ 2.** *Cho các số dương $a, b, c$ và $a^2 + b^2 + c^2 = 27$. Chứng minh rằng: $a^3 + b^3 + c^3 \ge 81$.*

Vai trò bình đẳng của $a, b, c$ gợi ta dự đoán dấu bằng trong bất đẳng thức trên xảy ra khi $a = b = c = 3$.

Ta cần tìm một bất đẳng thức thể hiện quan hệ giữa $a^2 + b^2 + c^2$ và $a^3 + b^3 + c^3$. Từ sự chênh lệch số mũ của $a^3$ và $a^2$ ta nghĩ đến áp dụng bất đẳng thức Côsi cho 3 số dương $a^3, a^3$ và hằng số $k$. Nhưng cần chọn $k$ là số nào? Để ý rằng dấu bằng trong bất đẳng thức Côsi xảy ra khi $a = b = c$, lúc đó $3a^2 = 27 \implies a = 3$. Do đó ta nghĩ đến thử chọn $k = 3^3 = 27$.

Ta có: $a^3 + a^3 + 27 \ge 3\sqrt[3]{a^3 \cdot a^3 \cdot 27} = 9a^2$.
Tương tự: $b^3 + b^3 + 27 \ge 9b^2$; $c^3 + c^3 + 27 \ge 9c^2$.
Cộng từng vế các bất đẳng thức trên ta được:
$$2(a^3 + b^3 + c^3) + 3 \cdot 27 \ge 9(a^2 + b^2 + c^2).$$
Suy ra: $a^3 + b^3 + c^3 \ge 81$.

**Ví dụ 3.** *Giải phương trình $4x^2 + \sqrt{2x + 1} + 5 = 12x$.*

Nhờ kinh nghiệm giải một số bài tương tự, ta thử chuyển phương trình này thành hệ phương trình đối xứng loại 2 bằng cách đặt $\sqrt{2x + 1} = ay + b$ với các hằng số $a, b$ nào đó. Khi đó, ta có:
$$\begin{cases} 4x^2 + ay + b + 5 = 12x \\ 2x + 1 = (ay + b)^2 \end{cases} \iff \begin{cases} 4x^2 - 12x + ay + b + 5 = 0 \\ a^2 y^2 + 2aby - 2x + b^2 - 1 = 0. \end{cases}$$

Xác định $a, b$ sao cho hệ trên là hệ đối xứng loại 2, tức là:
$$\frac{a^2}{4} = \frac{2ab}{-12} = \frac{-2}{a} = \frac{b^2 - 1}{b + 5} \iff \begin{cases} a = -2 \\ b = 3. \end{cases}$$

Vậy, nếu đặt $\sqrt{2x + 1} = -2y + 3$ với điều kiện $-2y + 3 \ge 0 \iff y \le \dfrac{3}{2}$, ta có hệ:
$$\begin{cases} 4x^2 - 2y + 3 + 5 = 12x \\ 2x + 1 = (-2y + 3)^2 \end{cases} \iff \begin{cases} 2x^2 - 6x - y + 4 = 0 \\ 2y^2 - 6y - x + 4 = 0 \end{cases}$$
$$\iff \begin{cases} (2x^2 - 6x - y + 4) - (2y^2 - 6y - x + 4) = 0 \\ 2x^2 - 6x - y + 4 = 0 \end{cases} \iff \begin{cases} (x - y)(2x + 2y - 5) = 0 \\ 2x^2 - 6x - y + 4 = 0. \end{cases}$$

Đến đây việc giải phương trình đã cho không còn mấy khó khăn.

Qua một số ví dụ trên có thể thấy những lời giải *thiếu tự nhiên* cũng nhiều khi là xuất phát từ sự tìm tòi, khai thác giả thiết kết hợp với việc nhận xét, đánh giá để đưa ra những dự đoán hợp lí, rồi chứng minh các bài toán trung gian đơn giản.

---

## Đội tuyển học sinh Việt Nam dự thi Toán quốc tế 2000

Cuộc thi Olympic Toán quốc tế lần thứ 41 sẽ được tổ chức vào tháng 7 năm 2000 tại Hàn Quốc. Đội tuyển Việt Nam đã được tập trung huấn luyện để dự thi. Đoàn gồm 6 học sinh:

1. **Bùi Viết Lộc**
2. **Cao Vũ Dân**
3. **Nguyễn Minh Hoài**
4. **Đỗ Đức Nhật Quang**  
   *(Bốn bạn đều ở lớp 12 khối Phổ thông chuyên Toán – Tin, trường ĐHKHTN–ĐHQG Hà Nội)*
5. **Nguyễn Phi Lê** (nữ), lớp 12, trường THPT Lam Sơn, Thanh Hóa
6. **Bùi Việt Hà**, lớp 11, trường THPT chuyên Thái Bình

Chúc các bạn đạt thành tích tốt trong kì thi Toán quốc tế. — *THTT*
