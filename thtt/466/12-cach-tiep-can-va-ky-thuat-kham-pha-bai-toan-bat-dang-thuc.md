---
layout: thtt_article
title: "Cách tiếp cận và kỹ thuật khám phá bài toán bất đẳng thức"
slug: 12-cach-tiep-can-va-ky-thuat-kham-pha-bai-toan-bat-dang-thuc
section: "Diễn đàn dạy học Toán"
author: "Huỳnh Duy Thủy (GV THPT Tăng Bạt Hổ, Hoài Nhơn, Bình Định)"
issue: 466
month: "04"
year: 2016
magazine_pages: "27–31"
pages: [29, 30, 31, 32, 33]
lang: vi
permalink: /thtt/466/12-cach-tiep-can-va-ky-thuat-kham-pha-bai-toan-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/photos/header-dien-dan-day-hoc.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học Toán">
</figure>

Khi đối diện với một bài toán, mỗi người đều có một cách tiếp cận, một cách nghĩ dựa theo hiểu biết của riêng mình. Tuy nhiên không phải bao giờ cách tiếp cận ấy, cách nghĩ ấy cũng đúng hướng và khả thi. Chính vì thế bài viết này đi sâu luận bàn về *cách tiếp cận và kỹ thuật khám phá một bài toán*. Cụ thể là về cách tiếp cận và kỹ thuật khám phá trong bài toán chứng minh BĐT, bài toán thường xuất hiện trong các kỳ thi chọn học sinh giỏi.

Với mỗi bài toán, có thể có những cách tiếp cận sau:

- **Cách tiếp cận algorit:** Cách tiếp cận này được thực hiện theo tuyến, với quy tắc định sẵn mà trình tự được dựa theo dạng bài, kiểu bài có tính khuôn mẫu.
- **Cách tiếp cận suy lý:** Tiếp cận dựa trên hệ thống các suy luận có ràng buộc tương hỗ, nhằm bắc được nhịp cầu, gắn kết giữa điều đã biết với điều cần tìm.
- **Tiếp cận bằng kinh nghiệm:** Dựa trên những trải nghiệm, va chạm đã được tích lũy, đúc kết qua cả một quá trình để tìm ra những đặc điểm, tính chất tiềm ẩn trong bài toán, phát hiện được sợi dây ràng buộc, liên lạc giữa nội dung ẩn dấu với nội dung cần hướng tới.
- **Tiếp cận sáng tạo:** Cách tiếp cận này có tính đột phá, được tạo ra từ những ý nghĩ mới mang tính bước ngoặc, khác lạ, độc lập, tinh tế trong tư duy.
- **Tiếp cận kết nối:** Để giải quyết được một bài toán khó ngoài việc nắm chắc kiến thức căn bản, nền tảng như định nghĩa, định lý, ... ta còn cần phải tập dượt, rèn luyện kỹ năng giải quyết những bài toán đơn giản hơn, vừa sức hơn. Những bài toán này đóng vai trò như những bài toán trung gian, và việc kết nối những bài toán trung gian này một cách hợp lý ta sẽ nhận được những bài toán hay. Cách tiếp cận này rất phổ biến trong học toán, nghiên cứu toán.

Bài viết được trình bày chi tiết kể cả phần biến đổi ở lời giải mỗi bài toán nhằm tạo ra cách nhìn đa chiều, rõ ràng về cách tiếp cận và kỹ thuật khám phá bài toán BĐT.

### Bài toán 1 *(IMO 42 – USA)*
Cho các số thực dương $a, b, c$. Chứng minh rằng:

$$\frac{a}{\sqrt{a^2 + 8bc}} + \frac{b}{\sqrt{b^2 + 8ca}} + \frac{c}{\sqrt{c^2 + 8ab}} \ge 1.$$

Bất đẳng thức này xuất hiện trong kì thi IMO 42 năm 2001 tổ chức tại Mỹ, bài toán này do đoàn Hàn Quốc đề nghị. Một bất đẳng thức thật là đẹp! Đẹp không chỉ ở hình thức của nó mà còn bởi có nhiều cách tiếp cận. Tác giả đã tìm hiểu và đưa ra 4 lời giải từ các tài liệu hiện hành. Ngoài ra, tác giả cũng tự đưa ra một lời giải mới, độc lập với 4 lời giải trên.

**Lời giải 1** *(Vận dụng hàm số).* Xét hàm số $f(x) = \dfrac{1}{\sqrt{x}}$ trên khoảng $(0; +\infty)$. Ta có

$$f'(x) = -\frac{1}{2\sqrt{x^3}},\qquad f''(x) = \frac{3}{4} \cdot \frac{1}{\sqrt{x^5}} > 0,\ \forall x > 0.$$

Suy ra đồ thị hàm số $f(x)$ lõm trên $(0; +\infty)$. Sử dụng bất đẳng thức Jensen ta được:

$$\frac{a}{\sqrt{a^2 + 8bc}} + \frac{b}{\sqrt{b^2 + 8ca}} + \frac{c}{\sqrt{c^2 + 8ab}} = a \cdot f(a^2 + 8bc) + b \cdot f(b^2 + 8ca) + c \cdot f(c^2 + 8ab)$$

$$\ge (a + b + c) \cdot f\!\left[\frac{a(a^2 + 8bc) + b(b^2 + 8ca) + c(c^2 + 8ab)}{a + b + c}\right] = (a + b + c) \cdot f\!\left(\frac{a^3 + b^3 + c^3 + 24abc}{a + b + c}\right)$$

$$= \frac{a + b + c}{\sqrt{\dfrac{a^3 + b^3 + c^3 + 24abc}{a + b + c}}} \ge \frac{a + b + c}{\sqrt{\dfrac{a^3 + b^3 + c^3 + 3(a + b)(b + c)(c + a)}{a + b + c}}} = \frac{a + b + c}{\sqrt{(a + b + c)^2}} = 1.$$

**Lời giải 2** *(Vận dụng BĐT Chebyshev, BĐT Cauchy và BĐT Bunyakovsky).* Đặt $P$ bằng vế trái của bất đẳng thức cần chứng minh. Không mất tính tổng quát, giả sử $a \ge b \ge c$. Sử dụng các BĐT Chebyshev, Cauchy và Bunyakovsky, ta có:

$$P \ge \frac{a}{\sqrt{a^2 + b^2 + c^2 + 6bc}} + \frac{b}{\sqrt{a^2 + b^2 + c^2 + 6ca}} + \frac{c}{\sqrt{a^2 + b^2 + c^2 + 6ab}}$$

$$\ge \frac{1}{3}(a + b + c)\left(\frac{1}{\sqrt{a^2 + b^2 + c^2 + 6bc}} + \frac{1}{\sqrt{a^2 + b^2 + c^2 + 6ca}} + \frac{1}{\sqrt{a^2 + b^2 + c^2 + 6ab}}\right)$$

$$\ge \frac{1}{3}(a + b + c) \cdot \frac{9}{\sqrt{a^2 + b^2 + c^2 + 6bc} + \sqrt{a^2 + b^2 + c^2 + 6ca} + \sqrt{a^2 + b^2 + c^2 + 6ab}}$$

$$\ge \frac{1}{3}(a + b + c) \cdot \frac{9}{\sqrt{3\left[(a^2 + b^2 + c^2 + 6bc) + (a^2 + b^2 + c^2 + 6ca) + (a^2 + b^2 + c^2 + 6ab)\right]}} = 1.$$

**Lời giải 3** *(Vận dụng BĐT Bunyakovsky).* Sử dụng BĐT Bunyakovsky, ta có:

$$(a + b + c)^2 \le \left(\frac{a}{\sqrt{a^2 + 8bc}} + \frac{b}{\sqrt{b^2 + 8ca}} + \frac{c}{\sqrt{c^2 + 8ab}}\right)\left(a\sqrt{a^2 + 8bc} + b\sqrt{b^2 + 8ca} + c\sqrt{c^2 + 8ab}\right)$$

$$= \left(\frac{a}{\sqrt{a^2 + 8bc}} + \frac{b}{\sqrt{b^2 + 8ca}} + \frac{c}{\sqrt{c^2 + 8ab}}\right)\left(\sqrt{a}\sqrt{a^3 + 8abc} + \sqrt{b}\sqrt{b^3 + 8abc} + \sqrt{c}\sqrt{c^3 + 8abc}\right)$$

$$\le \left(\frac{a}{\sqrt{a^2 + 8bc}} + \frac{b}{\sqrt{b^2 + 8ca}} + \frac{c}{\sqrt{c^2 + 8ab}}\right)\sqrt{(a + b + c)(a^3 + b^3 + c^3 + 24abc)}$$

$$\le \left(\frac{a}{\sqrt{a^2 + 8bc}} + \frac{b}{\sqrt{b^2 + 8ca}} + \frac{c}{\sqrt{c^2 + 8ab}}\right)\sqrt{(a + b + c)(a + b + c)^3}.$$

Vậy $\dfrac{a}{\sqrt{a^2 + 8bc}} + \dfrac{b}{\sqrt{b^2 + 8ca}} + \dfrac{c}{\sqrt{c^2 + 8ab}} \ge 1$.

**Lời giải 4** *(Sử dụng bất đẳng thức trung gian).* Trước hết ta chứng minh BĐT đại diện

$$\frac{a}{\sqrt{a^2 + 8bc}} \ge \frac{a^{\frac{4}{3}}}{a^{\frac{4}{3}} + b^{\frac{4}{3}} + c^{\frac{4}{3}}} \Leftrightarrow \left(a^{\frac{4}{3}} + b^{\frac{4}{3}} + c^{\frac{4}{3}}\right)^2 \ge a^{\frac{2}{3}}(a^2 + 8bc).$$

Thật vậy ta có:

$$\left(a^{\frac{4}{3}} + b^{\frac{4}{3}} + c^{\frac{4}{3}}\right)^2 - \left(a^{\frac{4}{3}}\right)^2 = \left(b^{\frac{4}{3}} + c^{\frac{4}{3}}\right)\left(a^{\frac{4}{3}} + a^{\frac{4}{3}} + b^{\frac{4}{3}} + c^{\frac{4}{3}}\right) \ge \left(2b^{\frac{2}{3}}c^{\frac{2}{3}}\right)\left(4a^{\frac{2}{3}}b^{\frac{1}{3}}c^{\frac{1}{3}}\right) = 8a^{\frac{2}{3}}bc.$$

Suy ra $\left(a^{\frac{4}{3}} + b^{\frac{4}{3}} + c^{\frac{4}{3}}\right)^2 \ge \left(a^{\frac{4}{3}}\right)^2 + 8a^{\frac{2}{3}}bc = a^{\frac{2}{3}}(a^2 + 8bc)$.

Vậy:

$$\frac{a}{\sqrt{a^2 + 8bc}} \ge \frac{a^{\frac{4}{3}}}{a^{\frac{4}{3}} + b^{\frac{4}{3}} + c^{\frac{4}{3}}};\qquad \frac{b}{\sqrt{b^2 + 8ca}} \ge \frac{b^{\frac{4}{3}}}{a^{\frac{4}{3}} + b^{\frac{4}{3}} + c^{\frac{4}{3}}};\qquad \frac{c}{\sqrt{c^2 + 8ab}} \ge \frac{c^{\frac{4}{3}}}{a^{\frac{4}{3}} + b^{\frac{4}{3}} + c^{\frac{4}{3}}}.$$

Từ đó ta nhận được:

$$\frac{a}{\sqrt{a^2 + 8bc}} + \frac{b}{\sqrt{b^2 + 8ca}} + \frac{c}{\sqrt{c^2 + 8ab}} \ge \frac{a^{\frac{4}{3}} + b^{\frac{4}{3}} + c^{\frac{4}{3}}}{a^{\frac{4}{3}} + b^{\frac{4}{3}} + c^{\frac{4}{3}}} = 1.$$

**Lời giải 5.** Đặt $x = \dfrac{a}{\sqrt{a^2 + 8bc}}$, $y = \dfrac{b}{\sqrt{b^2 + 8ca}}$, $z = \dfrac{c}{\sqrt{c^2 + 8ab}}$.

Do đó $\dfrac{a^2}{8bc} = \dfrac{x^2}{1 - x^2}$, $\dfrac{b^2}{8ca} = \dfrac{y^2}{1 - y^2}$, $\dfrac{c^2}{8ab} = \dfrac{z^2}{1 - z^2}$.

Nhận xét rằng: $0 < x < 1$, $0 < y < 1$, $0 < z < 1$. Từ đó ta có:

$$\frac{a^2}{8bc} \cdot \frac{b^2}{8ca} \cdot \frac{c^2}{8ab} = \frac{x^2}{1 - x^2} \cdot \frac{y^2}{1 - y^2} \cdot \frac{z^2}{1 - z^2} \Leftrightarrow \frac{x^2}{1 - x^2} \cdot \frac{y^2}{1 - y^2} \cdot \frac{z^2}{1 - z^2} = \frac{1}{512}$$

$$\Leftrightarrow (1 - x^2)(1 - y^2)(1 - z^2) = 512x^2y^2z^2.$$

Như vậy ta chuyển bài toán đã cho về bài toán tương đương sau: *Cho ba số thực $x, y, z$ thuộc khoảng $(0; 1)$ thỏa mãn điều kiện $(1 - x^2)(1 - y^2)(1 - z^2) = 512x^2y^2z^2$ $(*)$. Chứng minh rằng: $x + y + z \ge 1$.*

Ta chứng minh bài toán này bằng phương pháp phản chứng. Giả sử $0 < x + y + z < 1$. Khi đó ta có:

$$1 - x^2 > (x + y + z)^2 - x^2 > 0,\qquad 1 - y^2 > (x + y + z)^2 - y^2 > 0,\qquad 1 - z^2 > (x + y + z)^2 - z^2 > 0.$$

Do đó: $(1 - x^2)(1 - y^2)(1 - z^2) > \left[(x + y + z)^2 - x^2\right]\left[(x + y + z)^2 - y^2\right]\left[(x + y + z)^2 - z^2\right]$.

Mặt khác

$$\left[(x + y + z)^2 - x^2\right]\left[(x + y + z)^2 - y^2\right]\left[(x + y + z)^2 - z^2\right]$$

$$= (y + z)(x + y + z + x)(x + z)(x + y + z + y)(x + y)(x + y + z + z)$$

$$\ge 2\sqrt{yz} \cdot 4\sqrt[4]{x^2yz} \cdot 2\sqrt{xz} \cdot 4\sqrt[4]{xy^2z} \cdot 2\sqrt{xy} \cdot 4\sqrt[4]{xyz^2} \ge 512x^2y^2z^2.$$

Từ đó ta nhận được $(1 - x^2)(1 - y^2)(1 - z^2) > 512x^2y^2z^2$, kết quả này trái với giả thiết $(*)$. Vậy $x + y + z \ge 1$. BĐT đã cho được chứng minh.

*Nhận xét.* Mỗi cách tiếp cận bài toán mang một ý tưởng riêng, cho ta một cách khám phá bài toán theo những khía cạnh khác nhau. Điều đáng ghi nhận ở bài toán này là tính đồng bậc của các biểu thức được khai thác triệt để, dưới nhiều góc độ khác nhau. Bài toán như một bức tranh thật nhiều màu sắc!

### Bài toán 2 *(Italia MO)*
Cho $a, b, c$ là ba số thực thuộc đoạn $[0; 1]$. Chứng minh rằng:

$$a^2 + b^2 + c^2 \le a^2b + b^2c + c^2a + 1.$$

**Lời giải 1** *(Đáp án của ban tổ chức kỳ thi).* Biến đổi BĐT cần chứng minh:

$$a^2 + b^2 + c^2 \le a^2b + b^2c + c^2a + 1 \Leftrightarrow (b - 1)a^2 + b^2c + c^2a + 1 - b^2 - c^2 \ge 0.$$

Vì $0 \le a \le 1$ nên $a \ge a^2 \Leftrightarrow c^2a \ge c^2a^2$. Do đó:

$$(b - 1)a^2 + b^2c + c^2a + 1 - b^2 - c^2 \ge (b - 1)a^2 + b^2c + c^2a^2 + 1 - b^2 - c^2 = (c^2 + b - 1)a^2 + b^2c + 1 - b^2 - c^2.$$

Xét hàm số $f(a^2) = (c^2 + b - 1)a^2 + b^2c + 1 - b^2 - c^2$ trên đoạn $[0; 1]$. Lúc này bài toán được chuyển về việc chứng minh $f(a^2) \ge 0$, $\forall a^2 \in [0; 1]$.

- *TH1:* $c^2 + b - 1 = 0 \Leftrightarrow c^2 = 1 - b$. Khi đó $f(a^2) = b^2c + 1 - b^2 - 1 + b = b^2c + (b - b^2) \ge 0$. BĐT này luôn đúng vì $b \in [0, 1]$ nên $b \ge b^2$.
- *TH2:* $c^2 + b - 1 \ne 0$. Khi đó $f(a^2)$ là hàm số bậc nhất với biến là $a^2$ trên đoạn $[0; 1]$, đồ thị hàm số $f(a^2)$ là một đoạn thẳng. Như vậy để chứng minh $f(a^2) \ge 0$, ta cần phải chứng minh $\begin{cases} f(0) \ge 0 \\ f(1) \ge 0 \end{cases}$.

Thật vậy:

$$f(0) = b^2c + 1 - b^2 - c^2 = -b^2(1 - c) + (1 - c)(1 + c) = (1 - c)(-b^2 + 1 + c) = (1 - c)\left[c + (1 - b^2)\right] \ge 0$$

(điều này hiển nhiên đúng vì $b, c \in [0; 1]$), và

$$f(1) = c^2 + b - 1 + b^2c + 1 - b^2 - c^2 = b^2c + (b - b^2) \ge 0$$

(BĐT này đúng vì $b, c \in [0; 1]$). Với cả hai trường hợp đã xét, ta đều có $f(a^2) \ge 0$ với $a \in [0, 1]$ (đpcm).

**Lời giải 2** *(của tác giả).* Từ giả thiết $a, b, c \in [0, 1]$ suy ra: $(a - 1)(b - 1)(c - 1) \le 0$

$$\Leftrightarrow abc - ab - bc - ca + a + b + c - 1 \le 0 \Leftrightarrow a(1 - b) + b(1 - c) + c(1 - a) \le 1 - abc \le 1 \qquad (1)$$

(do $abc \ge 0$). Mặt khác, vì $a, b, c \in [0; 1]$, nên

$$a(1 - b) + b(1 - c) + c(1 - a) \ge a^2(1 - b) + b^2(1 - c) + c^2(1 - a). \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $a^2(1 - b) + b^2(1 - c) + c^2(1 - a) \le 1 \Leftrightarrow a^2 + b^2 + c^2 \le a^2b + b^2c + c^2a + 1$ (đpcm).

Dấu đẳng thức xảy ra khi $(a, b, c) = (1, 1, 0)$ hoặc $(a, b, c) = (0, 0, 1)$ và các hoán vị của 2 bộ số trên.

**Lời giải 3** *(của tác giả).* BĐT cần chứng minh tương đương với: $a^2(1 - b) + b^2(1 - c) + c^2(1 - a) \le 1$.

Mặt khác: $a^2(1 - b) + b^2(1 - c) + c^2(1 - a) \le a(1 - b) + b(1 - c) + c(1 - a) + abc$.

Ta sẽ chứng minh $a(1 - b) + b(1 - c) + c(1 - a) + abc \le 1 \Leftrightarrow a + b + c - ab - bc - ca + abc \le 1$, BĐT này hiển nhiên đúng do $a, b, c \in [0; 1]$.

*Nhận xét.* Trong ba cách tiếp cận trên, giả thiết $a, b, c \in [0; 1]$ được khai thác dưới nhiều khía cạnh. Điểm hay trong cách xử lý của lời giải 1 là ta đã vận dụng được tính chất của đoạn thẳng để chứng minh $f(x) \ge 0, \forall x \in [\alpha; \beta]$ mà không phải xét tính chất đồng biến, nghịch biến của hàm số $f(x)$. Như vậy để chứng minh $f(x) \le 0, \forall x \in [\alpha; \beta]$ với $f$ là hàm bậc nhất trên $[\alpha; \beta]$ thì ta chỉ cần chứng minh $\begin{cases} f(\alpha) \le 0 \\ f(\beta) \le 0 \end{cases}$.

### Bài toán 3 *(USA MO)*
Cho ba số thực không âm $x, y, z$ thỏa mãn điều kiện $x + y + z = 1$. Chứng minh rằng:

$$x^3 + y^3 + z^3 + 6xyz \ge \frac{1}{4}. \qquad (1)$$

**Lời giải 1** *(Đáp án của ban tổ chức kỳ thi).* Từ giả thiết, suy ra $x, y, z \in [0; 1]$. Ta có:

$$x^3 + y^3 + z^3 + 6xyz \ge \frac{1}{4} \Leftrightarrow x^3 + (y + z)^3 - 3yz(y + z) + 6xyz - \frac{1}{4} \ge 0$$

$$\Leftrightarrow x^3 + (1 - x)^3 - 3yz(1 - x) + 6xyz - \frac{1}{4} \ge 0 \qquad (\text{do } y + z = 1 - x)$$

$$\Leftrightarrow x^3 + 1 - 3x + 3x^2 - x^3 - 3yz + 3xyz + 6xyz - \frac{1}{4} \ge 0 \Leftrightarrow (3x - 1)yz + x^2 - x + \frac{1}{4} \ge 0.$$

Ta đánh giá tích số $yz$. Ta có $0 \le yz \le \left(\dfrac{y + z}{2}\right)^2 = \dfrac{(1 - x)^2}{4}$.

Xét hàm số $f(yz) = (3x - 1)yz + x^2 - x + \dfrac{1}{4}$ trên đoạn $\left[0; \dfrac{(1 - x)^2}{4}\right]$. Như vậy ta phải chứng minh BĐT $f(yz) \ge 0$, $\forall yz \in \left[0; \dfrac{(1 - x)^2}{4}\right]$.

- Nếu $3x - 1 = 0 \Leftrightarrow x = \dfrac{1}{3}$, khi đó $f(yz) = \dfrac{1}{9} - \dfrac{1}{3} + \dfrac{1}{4} = \dfrac{1}{36} > 0$. Suy ra BĐT $f(yz) \ge 0$ hiển nhiên đúng.
- Nếu $3x - 1 \ne 0 \Leftrightarrow x \ne \dfrac{1}{3}$, khi đó $f(yz)$ là hàm số bậc nhất. Trên đoạn $\left[0; \dfrac{(1 - x)^2}{4}\right]$ đồ thị hàm số $f(yz)$ là một đoạn thẳng. Lúc này để chứng minh $f(yz) \ge 0$ ta sẽ chứng minh $\begin{cases} f(0) \ge 0 \\ f\!\left[\dfrac{(1 - x)^2}{4}\right] \ge 0 \end{cases}$.

Thật vậy: $f(0) = x^2 - x + \dfrac{1}{4} = \left(x - \dfrac{1}{2}\right)^2 \ge 0$;

$$f\!\left[\frac{(1 - x)^2}{4}\right] = (3x - 1)\frac{(1 - x)^2}{4} + x^2 - x + \frac{1}{4} = \frac{3}{4}x\left(x^2 - x + \frac{1}{3}\right) = \frac{3}{4}x\left[\left(x - \frac{1}{2}\right)^2 + \frac{1}{12}\right] \ge 0$$

(vì $0 \le x \le 1$). Trong cả hai trường hợp ta đều có $f(yz) \ge 0$. BĐT $(1)$ được chứng minh.

**Lời giải 2** *(của tác giả).* Ta có $(1) \Leftrightarrow (3x - 1)yz + \left(x^2 - x + \dfrac{1}{4}\right) \ge 0$ $(*)$.

Ta sẽ chứng minh BĐT $(*)$. Thật vậy, không mất tính tổng quát, giả sử $x = \max\{x, y, z\}$. Do $x, y, z \in [0; 1]$ nên $x \ge \dfrac{1}{3} \Leftrightarrow 3x - 1 \ge 0$. Hiển nhiên $yz \ge 0$ và $x^2 - x + \dfrac{1}{4} = \left(x - \dfrac{1}{2}\right)^2 \ge 0$. Vậy BĐT $(*)$ được chứng minh.

*Nhận xét.* Ở cách tiếp cận thứ 2 với việc giả sử $x = \max\{x, y, z\}$ đem lại hiệu quả thật bất ngờ, một cách tiếp cận của sự trải nghiệm.

### Bài toán 4 *(IMO 24 – France)*
Cho $a, b, c$ là độ dài ba cạnh của một tam giác. Chứng minh

$$a^2b(a - b) + b^2c(b - c) + c^2a(c - a) \ge 0. \qquad (1)$$

**Lời giải 1** *(Khai thác yếu tố hình học).* Giả sử đường tròn nội tiếp $\triangle ABC$ tiếp xúc với các cạnh $BC, CA, AB$ lần lượt tại $M, N, K$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/466/figures/hinh-12-bai4-noi-tiep.svg' | relative_url }}" alt="Đường tròn nội tiếp tam giác ABC trong Bài toán 4">
</figure>

Đặt $AN = AK = x > 0$, $BK = BM = y > 0$, $CM = CN = z > 0$. Ta có $a = y + z$, $b = z + x$, $c = x + y$. Khi đó BĐT $(1)$ được viết thành

$$(y + z)^2(x + z)(y - x) + (x + z)^2(x + y)(z - y) + (x + y)^2(y + z)(x - z) \ge 0$$

$$\Leftrightarrow xy^3 + yz^3 + zx^3 - xyz(x + y + z) \ge 0 \Leftrightarrow xy^3 + yz^3 + zx^3 \ge xyz(x + y + z) \Leftrightarrow \frac{y^2}{z} + \frac{z^2}{x} + \frac{x^2}{y} \ge x + y + z.$$

Áp dụng BĐT Bunyakovsky cho các bộ số $\sqrt{z}; \sqrt{x}; \sqrt{y}$ và $\dfrac{y}{\sqrt{z}}; \dfrac{z}{\sqrt{x}}; \dfrac{x}{\sqrt{y}}$, ta có:

$$\left(\sqrt{z} \cdot \frac{y}{\sqrt{z}} + \sqrt{x} \cdot \frac{z}{\sqrt{x}} + \sqrt{y} \cdot \frac{x}{\sqrt{y}}\right)^2 \le (x + y + z)\left(\frac{y^2}{z} + \frac{z^2}{x} + \frac{x^2}{y}\right)$$

$$\Leftrightarrow (x + y + z)^2 \le (x + y + z)\left(\frac{y^2}{z} + \frac{z^2}{x} + \frac{x^2}{y}\right) \Leftrightarrow \frac{y^2}{z} + \frac{z^2}{x} + \frac{x^2}{y} \ge x + y + z \quad (\text{đpcm}).$$

**Lời giải 2** *(Phương pháp hàm số).* Do BĐT $(1)$ không đổi qua phép hoán vị vòng quanh nên ta giả sử $a = \max(a, b, c)$. Xét trường hợp $a \ge b \ge c$. Chia 2 vế BĐT $(1)$ cho $c^4$, ta được:

$$\left(\frac{a}{c}\right)^2 \cdot \frac{b}{c}\left(\frac{a}{c} - \frac{b}{c}\right) + \left(\frac{b}{c}\right)^2\left(\frac{b}{c} - 1\right) + \frac{a}{c}\left(1 - \frac{a}{c}\right) \ge 0. \qquad (2)$$

Đặt $x = \dfrac{a}{c}$; $y = \dfrac{b}{c}$ với $x \ge y \ge 1$. Khi đó BĐT $(2)$ trở thành: $x^3y - x^2y^2 + y^3 - y^2 + x - x^2 \ge 0$. Xét hàm số $f(x) = yx^3 - (y^2 + 1)x^2 + x + y^3 - y^2$ trên khoảng $[1; +\infty)$. Ta có

$$f'(x) = 3yx^2 - 2(y^2 + 1)x + 1$$

$$f''(x) = 2\left[3yx - (y^2 + 1)\right] \ge 2\left[3y^2 - (y^2 + 1)\right] = 2(2y^2 - 1) \ge 0,\ \forall y \ge 1.$$

Suy ra hàm số $f'(x)$ đồng biến trên $[1; +\infty)$. Khi đó: $f'(x) \ge f'(y) = y^3 - 2y + 1 = (y - 1)(y^2 + y - 1) \ge 0$, $\forall y \ge 1$. Suy ra hàm số $f(x)$ đồng biến trên $[1; +\infty)$.

Do đó $f(x) \ge f(y) = y^3 - 2y^2 + y = y(y - 1)^2 \ge 0$. Vậy $yx^3 - (y^2 + 1)x^2 + x + y^3 - y^2 \ge 0$. Làm tương tự đối với trường hợp $a \ge c \ge b$ ta cũng nhận được kết quả trên.

**Lời giải 3** *(Vận dụng BĐT hoán vị).* Ta có $(1) \Leftrightarrow a^3b + b^3c + c^3a \ge a^2b^2 + b^2c^2 + c^2a^2$.

Không mất tính tổng quát, giả sử $a \ge b \ge c$. Khi đó $bc \le ac \le ab$. Xét hiệu:

$$(a^2 + bc) - (b^2 + ac) = (a - b)(a + b) - c(a - b) = (a - b)(a + b - c) \ge 0$$

(vì $a, b, c$ là độ dài 3 cạnh của tam giác). Chứng minh tương tự, ta được $(b^2 + ac) - (c^2 + ab) \ge 0$. Sử dụng BĐT hoán vị với 2 dãy số sắp thứ tự ngược chiều nhau: $bc \le ac \le ab$, $a^2 + bc \ge b^2 + ac \ge c^2 + ab$, ta có:

$$bc(a^2 + bc) + ac(b^2 + ac) + ab(c^2 + ab) \le bc(b^2 + ac) + ac(c^2 + ab) + ab(a^2 + bc)$$

$$\Leftrightarrow a^2b^2 + b^2c^2 + c^2a^2 \le a^3b + b^3c + c^3a.$$

Làm như trên với trường hợp $a \ge c \ge b$, ta cũng có kết quả tương tự.

**Kết luận.** Với nhiều cách tiếp cận khác nhau, giúp ta lột tả được bản chất của bài toán, nhìn được bài toán từ phía bên trong, nắm chắc "cái lý", "cái ý tưởng" khai thác bài toán. Điều quan trọng là ta cần cập nhật, tập dượt, tự mình rèn luyện nhiều cách tiếp cận, khám phá giả thiết của bài toán, tạo cho mình những kinh nghiệm, nhằm tiếp cận bài toán một cách hợp lý, thông minh. Qua đó hình thành được những lời giải hay.
