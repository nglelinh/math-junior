---
layout: thtt_article
title: "Ngọn nguồn của khái niệm giới hạn"
slug: "05-ngon-nguon-cua-khai-niem-gioi-han"
section: "Lịch sử toán học"
author: "Nguyễn Thủy Thanh"
issue: 540
month: 6
year: 2022
magazine_pages: "16–20"
pages: "16–20"
lang: vi
permalink: /thtt/540/05-ngon-nguon-cua-khai-niem-gioi-han/
---

<figure class="thtt-fig thtt-sec-banner">
  <img src="{{ '/public/thtt/540/photos/sec-lich-su-toan-hoc.webp' | relative_url }}" alt="Lịch sử toán học">
</figure>

*NGUYỄN THỦY THANH (Trường ĐHKHTN – ĐHQG Hà Nội)*

Khái niệm giới hạn là một trong những khái niệm cơ bản và quan trọng nhất của Giải tích toán học, giữ vai trò then chốt trong việc xây dựng phép tính vi phân và tích phân. Quá trình hình thành và hoàn thiện khái niệm này trải dài hàng nghìn năm lịch sử, từ thời Hy Lạp cổ đại cho đến thế kỷ XIX.

## I. Tiền thân của khái niệm giới hạn

Trong thời kỳ Hy Lạp cổ đại, các nhà toán học như Antifont, Eudoxus và Archimedes đã tiếp cận những tư tưởng sơ khai của phép lấy giới hạn thông qua việc tính diện tích và thể tích các hình cong. Đặc biệt, phương pháp *vét kiệt* (do Eudoxus đề xuất và Archimedes vận dụng xuất sắc, về sau được nhà toán học thế kỷ XVII Saint-Vincent Gregorius đặt tên) chính là tiền thân trực tiếp của khái niệm giới hạn.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/photos/portrait-archimedes.webp' | relative_url }}" alt="Archimedes">
  <figcaption>Archimedes (287–212 TCN)</figcaption>
</figure>

Cơ sở lý thuyết của phương pháp vét kiệt được trình bày trong Mệnh đề X.1 bộ *Cơ sở* của Euclid: cho hai đại lượng dương $a$ và $b$ ($b < a$). Nếu từ $a$ ta bớt đi một lượng lớn hơn một nửa của nó, rồi từ phần còn lại lại bớt đi một lượng lớn hơn một nửa phần còn lại đó, và cứ tiếp tục quá trình ấy, thì sau một số hữu hạn bước ta sẽ nhận được một đại lượng nhỏ hơn $b$.

Gọi $\alpha_1, \alpha_2, \dots, \alpha_N$ là các phần còn lại sau từng bước. Khi đó:

$$\alpha_1 < \frac{a}{2}, \quad \alpha_2 < \frac{a}{2^2}, \quad \dots, \quad \alpha_N < \frac{a}{2^N}.$$

Với $N$ đủ lớn sao cho $\frac{a}{2^N} < b$, ta suy ra $\alpha_N < b$. Tuy nhiên, do tâm lý tránh né khái niệm "vô hạn thực tại", người Hy Lạp cổ đại luôn phải dùng phương pháp phản chứng để tránh trực tiếp thực hiện quá trình qua giới hạn.

## II. Thời kỳ Phục Hưng (thế kỷ XV–XVII)

Từ thời Phục Hưng, nhu cầu của cơ học, thiên văn học và vật lý đã thúc đẩy sự phát triển mạnh mẽ của các phương pháp liên quan đến đại lượng vô cùng bé và giới hạn, nổi bật với ba hướng tiếp cận chính:

### 1. Phương pháp bất khả phân của B. Cavalieri

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/photos/portrait-cavalieri.webp' | relative_url }}" alt="Bonaventura Cavalieri">
  <figcaption>Bonaventura Cavalieri (1598–1647)</figcaption>
</figure>

Bonaventura Cavalieri xem một hình phẳng được cấu thành từ vô số đoạn thẳng song song ("những cái bất khả phân"), và một vật thể không gian được cấu thành từ vô số tiết diện phẳng song song. Dựa trên quan điểm này, ông phát biểu nguyên lý Cavalieri cho phép so sánh diện tích và thể tích các hình mà không cần dùng đến lập luận phản chứng dài dòng của phương pháp vét kiệt.

### 2. Phương pháp các vô cùng bé hiện thực của J. Kepler

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/photos/portrait-kepler.webp' | relative_url }}" alt="Johannes Kepler">
  <figcaption>Johannes Kepler (1571–1630)</figcaption>
</figure>

Johannes Kepler sử dụng trực tiếp các đại lượng vô cùng bé hiện thực để tính thể tích các thùng rượu và diện tích hình tròn, hình elip. Ông coi đường tròn là một đa giác đều có vô số cạnh vô cùng bé, từ đó chia hình tròn thành vô số tam giác cân có đáy vô cùng bé và chiều cao bằng bán kính $R$, nhanh chóng thu được công thức diện tích $S = \frac{1}{2} \cdot 2\pi R \cdot R = \pi R^2$.

### 3. Phương pháp vô cùng bé tiềm năng của I. Newton và bước ngoặt ký hiệu

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/photos/portrait-newton.webp' | relative_url }}" alt="Isaac Newton">
  <figcaption>Isaac Newton (1643–1727)</figcaption>
</figure>

John Wallis (1655) là người đầu tiên đưa ra ký hiệu vô cực $\infty$ và thực hiện nhiều phép tính giới hạn sơ khai. Đến năm 1687, trong tác phẩm *Các nguyên lý toán học của triết học tự nhiên* (*Principia*), Isaac Newton đã đưa ra thuật ngữ **limes** (giới hạn) cùng 11 bổ đề nền tảng về *tỷ số đầu tiên và tỷ số cuối cùng* của các đại lượng đang biến thiên tiến tới triệt tiêu.

Năm 1696, Guillaume de L'Hospital xuất bản cuốn giáo trình giải tích vi phân đầu tiên, trong đó phát biểu quy tắc khử dạng vô định nổi tiếng. Sau đó, L. Euler và J. D'Alembert tiếp tục làm rõ bản chất biến thiên của giới hạn. Đặc biệt, năm 1786, Simon L'Huilier là người đầu tiên đề xuất ký hiệu $\lim$ (viết tắt của *limes*), dần trở thành chuẩn mực quốc tế (về sau G. Cantor còn góp phần hoàn thiện nền tảng lý thuyết tập hợp và số thực cho giải tích).

## III. Lý thuyết giới hạn hiện đại, định nghĩa và minh họa

Bước sang thế kỷ XIX, nhu cầu chặt chẽ hóa Giải tích đã dẫn đến sự ra đời của các định nghĩa giới hạn hoàn chỉnh nhờ công lao của Bernard Bolzano (1816), Augustin-Louis Cauchy (1821), Karl Weierstrass, Eduard Heine và sau này là G. H. Hardy (1908).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/photos/portrait-bolzano.webp' | relative_url }}" alt="Bernard Bolzano">
  <figcaption>Bernard Bolzano (1781–1848)</figcaption>
</figure>

### 1. Định nghĩa giới hạn dãy số theo ngôn ngữ $\varepsilon - N$

Số thực $a$ được gọi là giới hạn của dãy số $(x_n)$ khi $n \to \infty$, ký hiệu $\lim_{n \to \infty} x_n = a$, nếu với mọi số dương $\varepsilon$ bé tùy ý, tồn tại số tự nhiên $N_0$ (phụ thuộc vào $\varepsilon$) sao cho với mọi $n \ge N_0$ ta đều có:

$$|x_n - a| < \varepsilon.$$

**Thí dụ 1.** Chứng minh rằng $\lim_{n \to \infty} \frac{3n + 4}{2n + 1} = \frac{3}{2}$.

*Giải.* Với mọi số thực $\varepsilon > 0$ cho trước, ta xét:

$$\left|\frac{3n + 4}{2n + 1} - \frac{3}{2}\right| = \left|\frac{6n + 8 - 6n - 3}{2(2n + 1)}\right| = \frac{5}{2(2n + 1)}.$$

Để $\frac{5}{2(2n + 1)} < \varepsilon$, ta cần $2n + 1 > \frac{5}{2\varepsilon}$, tương đương với $n > \frac{5}{4\varepsilon} - \frac{1}{2}$.

Do đó, chỉ cần chọn $N_0 = \left[\frac{5}{4\varepsilon} - \frac{1}{2}\right] + 1$ (hoặc $N_0 = 1$ nếu biểu thức trong phần nguyên âm), thì với mọi $n \ge N_0$ ta có $\left|\frac{3n + 4}{2n + 1} - \frac{3}{2}\right| < \varepsilon$. Vậy $\lim_{n \to \infty} \frac{3n + 4}{2n + 1} = \frac{3}{2}$.

### 2. Định nghĩa giới hạn hàm số theo Cauchy ($\varepsilon - \delta$) và theo Heine (dãy số)

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/540/photos/portrait-heine.webp' | relative_url }}" alt="Heinrich Eduard Heine">
  <figcaption>Heinrich Eduard Heine (1821–1881)</figcaption>
</figure>

Cho hàm số $y = f(x)$ xác định trên một lân cận của điểm $x_0$ (có thể trừ điểm $x_0$).

- **Định nghĩa Cauchy ($\varepsilon - \delta$):** $\lim_{x \to x_0} f(x) = L$ nếu với mọi $\varepsilon > 0$, tồn tại $\delta > 0$ sao cho với mọi $x$ thỏa mãn $0 < |x - x_0| < \delta$ thì $|f(x) - L| < \varepsilon$.
- **Định nghĩa Heine (theo dãy số):** $\lim_{x \to x_0} f(x) = L$ nếu với mọi dãy số $(x_n)$ thuộc tập xác định thỏa mãn $x_n \ne x_0$ và $\lim_{n \to \infty} x_n = x_0$, ta đều có $\lim_{n \to \infty} f(x_n) = L$.

Hai định nghĩa trên là tương đương nhau và tạo thành trụ cột cho toàn bộ Giải tích toán học hiện đại.

**Thí dụ 2.** Chứng minh rằng $\lim_{x \to 4} \frac{x^2 - 16}{x^2 - 4x} = 2$.

*Cách 1 (theo định nghĩa Heine).* Tập xác định của hàm số là $D = \mathbb{R} \setminus \{0; 4\}$. Với mọi dãy $(x_n) \subset D$ sao cho $x_n \to 4$, khi $n$ đủ lớn thì $x_n \ne 0$ và $x_n \ne 4$, nên:

$$f(x_n) = \frac{x_n^2 - 16}{x_n^2 - 4x_n} = \frac{(x_n - 4)(x_n + 4)}{x_n(x_n - 4)} = \frac{x_n + 4}{x_n}.$$

Vì $\lim_{n \to \infty} x_n = 4$ nên $\lim_{n \to \infty} f(x_n) = \frac{4 + 4}{4} = 2$. Vậy $\lim_{x \to 4} f(x) = 2$.

*Cách 2 (theo định nghĩa Cauchy).* Với $x \ne 0$ và $x \ne 4$, ta có:

$$|f(x) - 2| = \left|\frac{x + 4}{x} - 2\right| = \frac{|4 - x|}{|x|}.$$

Xét $x$ đủ gần $4$ sao cho $|x - 4| < 2$, suy ra $2 < x < 6$, do đó $|x| > 2$ và:

$$|f(x) - 2| = \frac{|x - 4|}{|x|} < \frac{|x - 4|}{2}.$$

Với mọi $\varepsilon > 0$ cho trước, chọn $\delta = \min\{2; 2\varepsilon\} > 0$. Khi $0 < |x - 4| < \delta$, ta có $|x - 4| < 2$ và $|x - 4| < 2\varepsilon$, nên:

$$|f(x) - 2| < \frac{|x - 4|}{2} < \varepsilon.$$

Vậy $\lim_{x \to 4} \frac{x^2 - 16}{x^2 - 4x} = 2$.
