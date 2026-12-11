---
layout: thtt_article
title: "Khai thác một bất đẳng thức trong SGK Đại số 10 nâng cao"
slug: "11-khai-thac-mot-bat-dang-thuc-trong-sgk-dai-so-10-nang-cao"
section: "Diễn đàn dạy học toán"
author: "Trịnh Xuân Tình (GV trường THPT Phú Xuyên B, Hà Nội)"
issue: 379
month: "01"
year: 2009
magazine_pages: "28–29"
pages: "28–29"
lang: vi
permalink: /thtt/379/11-khai-thac-mot-bat-dang-thuc-trong-sgk-dai-so-10-nang-cao/
---

Trong SGK Đại số 10 nâng cao (trang 110) có bài toán cơ bản:

*Chứng minh rằng nếu $a \ge 0$ và $b \ge 0$ thì*

$$a^3 + b^3 \ge ab(a + b). \qquad (A)$$

*Đẳng thức xảy ra khi nào?*

Dù việc chứng minh $(A)$ rất đơn giản, nếu biết khai thác theo nhiều hướng ta có thể dẫn xuất ra hàng loạt bài toán bất đẳng thức quen thuộc và đặc sắc.

### Hướng 1

Với $a, b, c > 0$, áp dụng bất đẳng thức $(A)$ cho hai số $\dfrac{\sqrt[3]{a}}{b}$ và $\dfrac{1}{\sqrt[3]{a^2}}$ (hoặc trực tiếp chia hai vế), ta thu được:

$$\frac{a}{b^3} + \frac{1}{a^2} \ge \frac{1}{b^2} + \frac{1}{ab}.$$

Tương tự: $\dfrac{b}{c^3} + \dfrac{1}{b^2} \ge \dfrac{1}{c^2} + \dfrac{1}{bc}$ và $\dfrac{c}{a^3} + \dfrac{1}{c^2} \ge \dfrac{1}{a^2} + \dfrac{1}{ac}$. Cộng ba bất đẳng thức theo vế ta được:

**Bài toán 1.** *Với $a, b, c > 0$, chứng minh rằng*

$$\frac{a}{b^3} + \frac{b}{c^3} + \frac{c}{a^3} \ge \frac{1}{ab} + \frac{1}{bc} + \frac{1}{ca}.$$

Cũng từ $(A)$ ta suy ra $\dfrac{a^2}{b^3} + \dfrac{1}{a} \ge \dfrac{a}{b^2} + \dfrac{1}{b}$ *(lưu ý: từ $(A)$ với hai số dương cho $\dfrac{a^2}{b^3} + \dfrac{1}{a} \ge \dfrac{a}{b^2} + \dfrac{1}{b}$? Thực ra $\dfrac{a^2}{b^3} + \dfrac{1}{a^2}$ không đồng bậc; chính xác hơn từ $x^3 + y^3 \ge xy(x+y)$ với $x = \dfrac{a^{2/3}}{b}, y = \dfrac{1}{a^{1/3}}$ ta được $\dfrac{a^2}{b^3} + \dfrac{1}{a} \ge \dfrac{a}{b^2} + \dfrac{1}{b}$, bản in gốc ghi nhầm $\dfrac{1}{a^2}$ ở dòng đầu nhưng hai dòng sau ghi đúng $\dfrac{1}{b}, \dfrac{1}{c}$)*, và hai bất đẳng thức hoán vị tương tự:

$$\frac{b^2}{c^3} + \frac{1}{b} \ge \frac{b}{c^2} + \frac{1}{c}, \qquad \frac{c^2}{a^3} + \frac{1}{c} \ge \frac{c}{a^2} + \frac{1}{a}.$$

Cộng theo vế ta thu được:

**Bài toán 2.** *Với $a, b, c > 0$, chứng minh rằng*

$$\frac{a^2}{b^3} + \frac{b^2}{c^3} + \frac{c^2}{a^3} \ge \frac{a}{b^2} + \frac{b}{c^2} + \frac{c}{a^2}.$$

Mặt khác, theo bất đẳng thức AM–GM: $\dfrac{a}{b^2} + \dfrac{1}{a} \ge \dfrac{2}{b}$, $\dfrac{b}{c^2} + \dfrac{1}{b} \ge \dfrac{2}{c}$, $\dfrac{c}{a^2} + \dfrac{1}{c} \ge \dfrac{2}{a}$. Cộng lại suy ra $\dfrac{a}{b^2} + \dfrac{b}{c^2} + \dfrac{c}{a^2} \ge \dfrac{1}{a} + \dfrac{1}{b} + \dfrac{1}{c}$, từ đó có:

**Bài toán 3.** *Với $a, b, c > 0$, chứng minh rằng*

$$\frac{a^2}{b^3} + \frac{b^2}{c^3} + \frac{c^2}{a^3} \ge \frac{ab + bc + ca}{abc}.$$

### Hướng 2

Với $a, b, c > 0$, từ $(A)$ suy ra

$$\frac{1}{a^3 + b^3 + abc} \le \frac{1}{ab(a + b) + abc} = \frac{1}{ab(a + b + c)}.$$

Viết hai bất đẳng thức hoán vị tương tự rồi cộng lại, ta có:

**Bài toán 4.** *Với $a, b, c > 0$, chứng minh rằng*

$$\frac{1}{a^3 + b^3 + abc} + \frac{1}{b^3 + c^3 + abc} + \frac{1}{c^3 + a^3 + abc} \le \frac{1}{abc}.$$

Thêm điều kiện $abc = 1$ ta được:

**Bài toán 5.** *Với $a, b, c > 0$ và $abc = 1$, chứng minh rằng*

$$\frac{1}{a^3 + b^3 + 1} + \frac{1}{b^3 + c^3 + 1} + \frac{1}{c^3 + a^3 + 1} \le 1.$$

### Hướng 3

Từ $(A)$ suy ra $4(a^3 + b^3) \ge a^3 + b^3 + 3ab(a + b) = (a + b)^3$, hay

$$\frac{a^3 + b^3}{2} \ge \left(\frac{a + b}{2}\right)^3. \qquad (B)$$

Kết hợp với $\dfrac{1}{a} + \dfrac{1}{b} \ge \dfrac{4}{a + b}$ (với $a, b > 0$) ta thu được:

**Bài toán 6.** *Với $a, b > 0$, chứng minh rằng*

$$(a^3 + b^3)\left(\frac{1}{a} + \frac{1}{b}\right) \ge (a + b)^2.$$

Cũng từ $(B)$, với $a, b, c > 0$ ta có $\dfrac{1}{(a + b)^3} \ge \dfrac{1}{4(a^3 + b^3)} \Rightarrow \left(\dfrac{c}{a + b}\right)^3 \ge \dfrac{1}{4}\cdot\dfrac{c^3}{a^3 + b^3}$. Viết hai bất đẳng thức tương tự, cộng theo vế rồi áp dụng bất đẳng thức Nesbitt cho $a^3, b^3, c^3$:

$$\frac{a^3}{b^3 + c^3} + \frac{b^3}{c^3 + a^3} + \frac{c^3}{a^3 + b^3} \ge \frac{3}{2},$$

ta nhận được:

**Bài toán 7.** *Với $a, b, c > 0$, chứng minh rằng*

$$\left(\frac{a}{b + c}\right)^3 + \left(\frac{b}{c + a}\right)^3 + \left(\frac{c}{a + b}\right)^3 \ge \frac{3}{8}.$$

*(Bài T9/328 — THTT số 10/2004 khi $k = 3$)*

Từ $(B)$ ta cũng có $a + b \le \sqrt[3]{4(a^3 + b^3)} \Rightarrow \dfrac{c}{\sqrt[3]{a^3 + b^3}} \le \dfrac{c\sqrt[3]{4}}{a + b}$. Khi $a, b, c$ là ba cạnh của một tam giác thì $\dfrac{a}{b + c} + \dfrac{b}{c + a} + \dfrac{c}{a + b} < 2$, suy ra:

**Bài toán 8.** *Với $a, b, c$ là độ dài ba cạnh của một tam giác, chứng minh rằng*

$$\frac{a}{\sqrt[3]{b^3 + c^3}} + \frac{b}{\sqrt[3]{c^3 + a^3}} + \frac{c}{\sqrt[3]{a^3 + b^3}} < 2\sqrt[3]{4}.$$

*(Bài T4/323 — THTT số 5/2004)*

---

### Mừng xuân Kỷ Sửu

*Một khúc tâm tình với Tết Trâu,*
*Tớ mong vui khỏe, họ mơ giàu.*
*Hồn Thơ ca thế trời cao vút,*
*Chất Toán dò tìm biển thẳm sâu.*
*Bạn hữu gương tròn tâm tỏa sáng,*
*Sư huynh mực thước trọng hàng đầu.*
*Tương lai phía trước còn gian khó,*
*Lộc phú chi bằng khỏe tựa trâu.*

*Đào Tam (GV khoa Toán, ĐH Vinh)*
