---
layout: thtt_article
title: "Suy nghĩ sâu hơn về một bài toán"
slug: 08-suy-nghi-sau-hon-ve-mot-bai-toan
section: "Phương pháp giải toán"
author: "Nguyễn Tuấn Anh (GV THPT chuyên Nguyễn Quang Diêu, Đồng Tháp)"
issue: 514
month: "04"
year: 2020
magazine_pages: "31–36"
pages: [33, 34, 35, 36, 37, 38]
lang: vi
permalink: /thtt/514/08-suy-nghi-sau-hon-ve-mot-bai-toan/
---

<figure class="thtt-fig thtt-header">
<img src="{{ '/public/thtt/514/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Khi giải toán, việc dừng lại phân tích sâu một kết quả đơn giản giúp ta nhận ra mối liên hệ với nhiều bài toán bất đẳng thức khác. Dưới đây là một bất đẳng thức làm chặt BĐT Cauchy hai biến cùng hàng loạt ứng dụng thú vị.

## 1. Bài toán mở đầu *(19th Hong Kong MO – 2016)*

*Với $a, b$ là các số thực dương. Tìm số $\lambda \ge 0$ nhỏ nhất sao cho BĐT sau luôn đúng:*

$$\frac{a + b}{2} \ge \lambda\sqrt{ab} + (1 - \lambda)\sqrt{\frac{a^2 + b^2}{2} }.$$

**Lời giải.** Biến đổi BĐT thành:

$$\lambda\left[\sqrt{2(a^2 + b^2)} - 2\sqrt{ab}\right] \ge \sqrt{2(a^2 + b^2)} - (a + b) \Leftrightarrow \frac{2\lambda(a - b)^2}{\sqrt{2(a^2 + b^2)} + 2\sqrt{ab} } \ge \frac{(a - b)^2}{\sqrt{2(a^2 + b^2)} + a + b}.$$

Với $a \ne b$, điều này tương đương:

$$2\lambda \ge \frac{\sqrt{2(a^2 + b^2)} + 2\sqrt{ab} }{\sqrt{2(a^2 + b^2)} + a + b} = 1 - \frac{(\sqrt{a} - \sqrt{b})^2}{\sqrt{2(a^2 + b^2)} + a + b}.$$

Cho $a \to b$, vế phải tiến tới $1$, nên $2\lambda \ge 1 \Leftrightarrow \lambda \ge \dfrac{1}{2}$. Ngược lại, với $\lambda = \dfrac{1}{2}$, BĐT hiển nhiên đúng.

**Nhận xét.** Với $\lambda = \dfrac{1}{2}$, theo BĐT Bunyakovsky ta có chứng minh ngắn gọn:

$$\left(\sqrt{ab} + \sqrt{\frac{a^2 + b^2}{2} }\right)^2 \le (1 + 1)\left(ab + \frac{a^2 + b^2}{2}\right) = (a + b)^2.$$

Như vậy ta thu được bất đẳng thức làm chặt BĐT Cauchy hai biến:

$$a + b \ge \sqrt{ab} + \sqrt{\frac{a^2 + b^2}{2} }.$$

## 2. Một số ứng dụng

**Thí dụ 1** *(HSG lớp 9 – Đồng Tháp, 2018 – 2019).* *Với $a, b > 0$ thỏa mãn $a + b = 1$, chứng minh rằng*

$$\frac{2}{ab} + \frac{3}{a^2 + b^2} \ge 14.$$

**Lời giải.**
- *Cách 1 (Thuần nhất hóa):* Đưa về $\dfrac{2}{ab} + \dfrac{3}{a^2 + b^2} \ge \dfrac{14}{(a + b)^2}$, quy đồng rút gọn sẽ có ngay điều phải chứng minh.
- *Cách 2 (BĐT cổ điển):* Dùng BĐT Cauchy dạng phân thức $\dfrac{1}{nab} + \dfrac{1}{m(a^2 + b^2)} \ge \dfrac{4}{nab + m(a^2 + b^2)}$ với $n = 2m$, chọn $m = \dfrac{1}{3}, n = \dfrac{2}{3}$ rồi đánh giá phần còn lại của $\dfrac{1}{ab}$.
- *Cách 3 (Dùng bài toán mở đầu):* Từ $\sqrt{\dfrac{a^2 + b^2}{2} } \le 1 - \sqrt{ab}$ suy ra $\dfrac{3}{a^2 + b^2} \ge \dfrac{3}{2(1 - 2\sqrt{ab} + ab)}$. Ta cần chứng minh:

$$\frac{2}{ab} + \frac{3}{2(1 - 2\sqrt{ab} + ab)} \ge 14 \Leftrightarrow (1 - 2\sqrt{ab})(14ab\sqrt{ab} - 21ab + 4) \ge 0.$$

Điều này đúng vì $ab \le \dfrac{1}{4}$ và $14ab\sqrt{ab} - 21ab + 4 > \left(12ab\sqrt{ab} + \dfrac{3}{4}\right) - 21ab + 13ab \ge 9ab - 21ab + 13ab > 0$.

*Nhận xét:* Có thể mở rộng bài toán bằng cách chọn $x, y > 0$ sao cho $\dfrac{x}{ab} + \dfrac{y}{a^2 + b^2} \ge 4x + 2y$.

**Thí dụ 2** *(HSG lớp 9 – Bình Định, 2017 – 2018).* *Với $a, b > 0$ thỏa mãn $ab = 1$, tìm GTNN của $P = (a + b + 1)(a^2 + b^2) + \dfrac{4}{a + b}$.*

**Lời giải.** Từ bài toán mở đầu có $a + b \ge 1 + \sqrt{\dfrac{a^2 + b^2}{2} }$, kết hợp $a + b \le \sqrt{2(a^2 + b^2)}$, đặt $t = \sqrt{\dfrac{a^2 + b^2}{2} } \ge 1$, ta có:

$$P \ge 2(2 + t)t^2 + \frac{2}{t} = 2t^3 + 4t^2 + \frac{2}{t} \ge 8\sqrt[8]{\frac{t^3 \cdot t^3 \cdot t^2 \cdot t^2 \cdot t^2 \cdot t^2}{t \cdot t} } = 8\sqrt[8]{t^{12} } \ge 8.$$

Đẳng thức xảy ra khi và chỉ khi $a = b = 1$. Vậy $\min P = 8$.

**Thí dụ 3.** *Với $a, b > 0$, chứng minh rằng*

$$\frac{a^2}{b} + \frac{b^2}{a} + \sqrt{ab} \ge 3\sqrt{\frac{a^2 + b^2}{2} }.$$

**Lời giải.** Dùng bài toán mở đầu, ta chỉ cần chứng minh:

$$\frac{a^2}{b} + \frac{b^2}{a} + \sqrt{ab} \ge 3(a + b - \sqrt{ab}) \Leftrightarrow \frac{a^2}{b} + \frac{b^2}{a} - 2\sqrt{ab} \ge 3(\sqrt{a} - \sqrt{b})^2 \Leftrightarrow \frac{(\sqrt{a^3} - \sqrt{b^3})^2}{ab} \ge 3(\sqrt{a} - \sqrt{b})^2.$$

Theo BĐT Cauchy:

$$\frac{(\sqrt{a^3} - \sqrt{b^3})^2}{ab} = \frac{(\sqrt{a} - \sqrt{b})^2(a + b + \sqrt{ab})^2}{ab} \ge \frac{9(\sqrt{a} - \sqrt{b})^2 ab}{ab} = 9(\sqrt{a} - \sqrt{b})^2,$$

suy ra điều phải chứng minh.

*Nhận xét:* Tương tự, ta có kết quả mạnh hơn: $\dfrac{a^2}{b} + \dfrac{b^2}{a} + 3\sqrt{ab} \ge 5\sqrt{\dfrac{a^2 + b^2}{2} }$.

**Thí dụ 4** *(HSG lớp 9 – Bà Rịa – Vũng Tàu, 2017 – 2018).* *Với $a, b > 0$, chứng minh rằng*

$$\frac{a^2}{b} + \frac{b^2}{a} + 7(a + b) \ge 8\sqrt{2(a^2 + b^2)}.$$

**Lời giải.** Từ bài toán mở đầu có $\sqrt{2(a^2 + b^2)} \le 2(a + b - \sqrt{ab})$, nên ta cần:

$$\frac{a^2}{b} + \frac{b^2}{a} + 7(a + b) \ge 8(2a + 2b - 2\sqrt{ab}) \Leftrightarrow \frac{a^2}{b} + \frac{b^2}{a} \ge 9(a + b) - 16\sqrt{ab} \Leftrightarrow \frac{(\sqrt{a^3} - \sqrt{b^3})^2}{ab} \ge 9(\sqrt{a} - \sqrt{b})^2,$$

đúng theo chứng minh ở Thí dụ 3. Dấu bằng xảy ra khi và chỉ khi $a = b$.

**Thí dụ 5** *(HSG – Quảng Ninh, 2017 – 2018).* *Với $x, y \ne 0$ thỏa mãn $2(x^4 + y^4) = x^4y^4$, tìm GTNN của biểu thức*

$$P = \frac{x^2}{y^2 + 1} + \frac{y^2}{x^2 + 1} + \frac{1}{\sqrt{x^4 + y^4 + 1} }.$$

**Lời giải.** Đặt $t = x^2y^2$. Từ giả thiết $t^2 = 2(x^4 + y^4) \ge 4x^2y^2 = 4t \Rightarrow t \ge 4$.

- *Cách 1 (BĐT cổ điển):* Áp dụng BĐT Schwarz và BĐT Cauchy:

$$P = \frac{x^4}{x^2y^2 + x^2} + \frac{y^4}{x^2y^2 + y^2} + \frac{1}{\sqrt{x^4 + y^4 + 1} } \ge \frac{(x^2 + y^2)^2}{2x^2y^2 + x^2 + y^2} + \frac{1}{\sqrt{\frac{x^4y^4}{2} + 1} } \ge \frac{(x^2 + y^2)^2}{3x^2y^2} + \frac{1}{\sqrt{\frac{t^2}{2} + 1} } = \frac{t}{6} + \sqrt{\frac{2}{t^2 + 2} } + \frac{2}{3}.$$

Lại dùng BĐT Cauchy:

$$\frac{t}{6} + \sqrt{\frac{2}{t^2 + 2} } + \frac{2}{3} \ge 2\sqrt{\frac{t}{9} } + \sqrt{\frac{2}{t^2 + 2} } = 4\sqrt{\frac{t}{36} } + \sqrt{\frac{2}{t^2 + 2} } \ge 5\sqrt[5]{\sqrt{\frac{2t^4}{36^4(t^2 + 2)} } } \ge 5\sqrt[10]{\frac{256(t^2 + 2)}{9 \cdot 36^4(t^2 + 2)} } = \frac{5}{3}.$$

Dấu bằng xảy ra khi $x^2 = y^2 = 2$. Vậy $\min P = \dfrac{5}{3}$.

- *Cách 2:* Do $f(a) = \dfrac{a^2}{2x^2y^2 + a}$ đồng biến trên $(0; +\infty)$ và $x^2 + y^2 \ge \sqrt{x^2y^2} + \sqrt{\dfrac{x^4 + y^4}{2} } = \sqrt{t} + \dfrac{t}{2}$, ta có:

$$P \ge \frac{\left(\sqrt{t} + \dfrac{t}{2}\right)^2}{2t + \sqrt{t} + \dfrac{t}{2} } + \sqrt{\frac{2}{t^2 + 2} } = \frac{(2\sqrt{t} + t)^2}{10t + 4\sqrt{t} } + \sqrt{\frac{2}{t^2 + 2} },$$

từ đó dùng BĐT Cauchy hoặc đạo hàm trên $[4; +\infty)$ để suy ra $P \ge \dfrac{5}{3}$.

- *Cách 3:* Viết $P + 2 = (x^2 + y^2 + 1)\left(\dfrac{1}{y^2 + 1} + \dfrac{1}{x^2 + 1}\right) + \dfrac{1}{\sqrt{x^4 + y^4 + 1} } \ge 4 - \dfrac{4}{x^2 + y^2 + 2} + \dfrac{1}{\sqrt{\frac{t^2}{2} + 1} }$.
Thay $x^2 + y^2 \ge \sqrt{t} + \dfrac{t}{2}$ và $\dfrac{1}{\sqrt{\frac{t^2}{2} + 1} } = \dfrac{6}{2\sqrt{9\left(\frac{t^2}{2} + 1\right)} } \ge \dfrac{12}{t^2 + 20}$, ta được:

$$P - \frac{5}{3} \ge 2 - \frac{4}{\sqrt{t} + \frac{t}{2} + 2} + \frac{12}{t^2 + 20} - \frac{5}{3} = \frac{(\sqrt{t} - 2)\left(\sqrt{t^5} + 4t^2 + 8\sqrt{t} + 128 - 12\sqrt{t^3} - 24t\right)}{3\left(\sqrt{t} + \frac{t}{2} + 2\right)(t^2 + 20)} \ge 0$$

với mọi $t \ge 4$.

**Thí dụ 6** *(HSG lớp 10 – KHTN).* *Với $a, b, c > 0$ thỏa mãn $a + b + c = abc$, chứng minh rằng*

$$\sqrt{a^2 + b^2} + \sqrt{b^2 + c^2} + \sqrt{c^2 + a^2} + 3\sqrt{6} \le \sqrt{8}\,abc.$$

**Lời giải.** Thay $abc = a + b + c$, cần chứng minh $\sum_{\text{cyc} }\sqrt{a^2 + b^2} + 3\sqrt{6} \le 2\sqrt{2}(a + b + c)$.
Từ bài toán mở đầu: $\sqrt{a^2 + b^2} + \sqrt{2ab} \le \sqrt{2}(a + b)$. Cộng ba BĐT tương tự ta được:

$$\sum_{\text{cyc} }\sqrt{a^2 + b^2} + \sqrt{2}(\sqrt{ab} + \sqrt{bc} + \sqrt{ca}) \le 2\sqrt{2}(a + b + c).$$

Ta chỉ cần chứng minh $\sqrt{ab} + \sqrt{bc} + \sqrt{ca} \ge 3\sqrt{3}$. Điều này đúng vì theo BĐT Cauchy: $abc = a + b + c \ge 3\sqrt[3]{abc} \Rightarrow abc \ge 3\sqrt{3}$, và $(\sqrt{ab} + \sqrt{bc} + \sqrt{ca})^2 \ge 9\sqrt[3]{a^2b^2c^2} \ge 27$.

**Thí dụ 7** *(Toán Tuổi thơ).* *Với $x, y, z > 0$ thỏa mãn $xyz = 1$, chứng minh $\sqrt{x^2 + 1} + \sqrt{y^2 + 1} + \sqrt{z^2 + 1} \le \sqrt{2}(x + y + z)$.*

**Lời giải.** Áp dụng bài toán mở đầu cho $(x, 1)$: $\sqrt{x^2 + 1} + \sqrt{2x} \le \sqrt{2}(x + 1)$. Cộng vòng quanh:

$$\sum_{\text{cyc} }\sqrt{x^2 + 1} + \sqrt{2}(\sqrt{x} + \sqrt{y} + \sqrt{z}) \le \sqrt{2}(x + y + z + 3).$$

Vì $\sqrt{x} + \sqrt{y} + \sqrt{z} \ge 3\sqrt[6]{xyz} = 3$, suy ra điều phải chứng minh. Đẳng thức xảy ra khi $x = y = z = 1$.

**Thí dụ 8** *(Crux Mathematicorum).* *Với $a, b, c > 0$, chứng minh $\sqrt{a^2 + ac} + \sqrt{b^2 + ba} + \sqrt{c^2 + cb} \le \sqrt{2}(a + b + c)$.*

**Lời giải.** Áp dụng bài toán mở đầu cho $a$ và $\dfrac{a + c}{2}$:

$$\sqrt{\frac{a(a + c)}{2} } + \sqrt{\frac{a^2 + \left(\frac{a + c}{2}\right)^2}{2} } \le a + \frac{a + c}{2}.$$

Cộng vòng quanh được $\sum_{\text{cyc} }\sqrt{a^2 + ac} + \sum_{\text{cyc} }\sqrt{a^2 + \left(\frac{a + c}{2}\right)^2} \le 2\sqrt{2}(a + b + c)$.
Mặt khác $\sqrt{a^2 + \left(\frac{a + c}{2}\right)^2} \ge \dfrac{\sqrt{2} }{2}\left(a + \dfrac{a + c}{2}\right)$, cộng lại được $\sum_{\text{cyc} }\sqrt{a^2 + \left(\frac{a + c}{2}\right)^2} \ge \sqrt{2}(a + b + c)$, suy ra điều phải chứng minh.

*Nhận xét:* Ta còn thu được BĐT mạnh hơn: $\sum_{\text{cyc} }\sqrt{a^2 + ac} + \dfrac{1}{2}\sum_{\text{cyc} }\sqrt{5a^2 + 2ac + c^2} \le 2\sqrt{2}(a + b + c)$.

**Thí dụ 9** *(Chọn đội tuyển VMO – Bắc Giang, 2017 – 2018).* *Với $a, b, c > 0$ thỏa mãn $ab + bc + ca = 3abc$, chứng minh rằng*

$$\sqrt{\frac{a^2 + b^2}{a + b} } + \sqrt{\frac{b^2 + c^2}{b + c} } + \sqrt{\frac{c^2 + a^2}{c + a} } + 3 \le \sqrt{2}\left(\sqrt{a + b} + \sqrt{b + c} + \sqrt{c + a}\right).$$

**Lời giải.** Từ bài toán mở đầu suy ra $\sqrt{\dfrac{a^2 + b^2}{a + b} } + \sqrt{\dfrac{2ab}{a + b} } \le \sqrt{2(a + b)}$. Cộng vòng quanh, ta chỉ cần chứng minh:

$$\sqrt{\frac{2ab}{a + b} } + \sqrt{\frac{2bc}{b + c} } + \sqrt{\frac{2ca}{c + a} } \ge 3 \Leftrightarrow \sqrt{2abc}\left(\sqrt{\frac{1}{ac + bc} } + \sqrt{\frac{1}{ba + ca} } + \sqrt{\frac{1}{cb + ab} }\right) \ge 3.$$

Theo BĐT Cauchy và giả thiết $ab + bc + ca = 3abc$:

$$\sum_{\text{cyc} }\sqrt{\frac{1}{ac + bc} } \ge 3\sqrt[6]{\frac{1}{(ac + bc)(ba + ca)(cb + ab)} } \ge 3\sqrt[6]{\frac{1}{8a^3b^3c^3} } = \frac{3}{\sqrt{2abc} },$$

suy ra điều phải chứng minh.

**Thí dụ 10** *(Revista Matematica Timisoara).* *Với $a, b, c \ge 0$, chứng minh rằng*

$$3(a^2 - a + 1)(b^2 - b + 1)(c^2 - c + 1) \ge 1 + abc + a^2b^2c^2.$$

**Lời giải.**
- *Cách 1:* Từ bài toán mở đầu có $a^2 + 1 \ge a + \sqrt{\dfrac{a^4 + 1}{2} } \Leftrightarrow \sqrt{2}(a^2 - a + 1) \ge \sqrt{a^4 + 1}$.
Nhân hai BĐT cho $a, b$ và dùng Bunyakovsky: $2(a^2 - a + 1)(b^2 - b + 1) \ge \sqrt{(1 + a^4)(1 + b^4)} \ge 1 + a^2b^2$.
Ta chỉ cần chứng minh $3(1 + a^2b^2)(c^2 - c + 1) \ge 2(1 + abc + a^2b^2c^2)$, biến đổi tương đương thành:

$$\left[2(a^2b^2 + 3)c - (3a^2b^2 + 2ab + 3)\right]^2 + 3(ab - 1)^4 \ge 0 \quad \text{(luôn đúng).}$$

Dấu bằng xảy ra khi $a = b = c = 1$.

- *Cách 2:* Áp dụng $\sqrt{2}(a^2 - a + 1) \ge \sqrt{a^4 + 1}$ cho cả $a, b, c$, ta cần chứng minh:

$$9(1 + a^4)(1 + b^4)(1 + c^4) \ge 8(1 + abc + a^2b^2c^2)^2.$$

Dùng đánh giá $9(a^4 + 1)^3 \ge 8(a^6 + a^3 + 1)^2 \Leftrightarrow (a - 1)^4(a^8 + 4a^7 + 10a^6 + 4a^5 - 2a^4 + 4a^3 + 10a^2 + 4a + 1) \ge 0$, nhân ba BĐT rồi áp dụng BĐT Hölder:

$$(a^6 + a^3 + 1)(b^6 + b^3 + 1)(c^6 + c^3 + 1) \ge (a^2b^2c^2 + abc + 1)^3,$$

ta thu được điều phải chứng minh.

*Nhận xét (Gazeta Matematica):* Với cách làm trên, có thể chứng minh với $a, b, c, d \ge 0$:

$$(a^2 - a + 1)(b^2 - b + 1)(c^2 - c + 1)(d^2 - d + 1) \ge \left(\frac{1 + abcd}{2}\right)^2.$$

## 3. Kết luận

Nghiền ngẫm kỹ lưỡng sau mỗi bài toán giúp học sinh phát hiện những ý tưởng ẩn sâu và biến kết quả quen thuộc thành công cụ sắc bén để giải quyết nhiều bài toán mới.
