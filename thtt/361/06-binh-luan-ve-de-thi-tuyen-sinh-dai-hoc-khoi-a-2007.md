---
layout: thtt_article
title: "Bình luận về đề thi tuyển sinh Đại học khối A năm 2007"
slug: "06-binh-luan-ve-de-thi-tuyen-sinh-dai-hoc-khoi-a-2007"
section: "Chuẩn bị thi vào Đại học"
author: "Ngọc Thảo (Hà Nội)"
issue: 361
month: "07"
year: 2007
magazine_pages: "9–10, tiếp tr. 5"
pages: "9–10, 5"
lang: vi
permalink: /thtt/361/06-binh-luan-ve-de-thi-tuyen-sinh-dai-hoc-khoi-a-2007/
---

Đề thi TSĐH môn Toán khối A năm nay sát với chương trình phổ thông. Tỉ lệ giữa các câu dễ, trung bình, khó là hợp lí. Học sinh khá, giỏi với kiến thức chắc chắn mới có thể đạt được điểm cao. Việc giải đầy đủ và chính xác các câu II.2, IV.2... không phải đơn giản. Sau đây là lời giải một số câu trong đề thi và một số nhận xét về các lời giải đó.

### Câu I.2

*Cho hàm số*

$$y = \frac{x^2 + 2(m+1)x + m^2 + 4m}{x+2} \qquad (1)$$

*$m$ là tham số. Tìm $m$ để hàm số (1) có cực đại, cực tiểu, đồng thời các điểm cực trị của đồ thị cùng với gốc tọa độ $O$ tạo thành một tam giác vuông tại $O$.*

**Lời giải.** Ta có $y' = \dfrac{x^2 + 4x + 4 - m^2}{(x+2)^2}$. Hàm số có cực trị khi $m \neq 0$.

Giả sử $A$ và $B$ là các điểm cực trị của hàm số (1). Ta có $\overrightarrow{OA} = (-2-m; -2)$, $\overrightarrow{OB} = (-2+m; 4m-2)$.

$\triangle OAB$ vuông tại $O$ khi và chỉ khi $\overrightarrow{OA} \cdot \overrightarrow{OB} = 0$, hay

$$m^2 + 8m - 8 = 0 \iff m = -4 \pm 2\sqrt{6} \quad (\text{thỏa mãn } m \neq 0). \quad \square$$

*Nhận xét.* Nếu sử dụng định lí Pythagore cho tam giác vuông $OAB$ thì lời giải sẽ dài, tính toán phức tạp hơn.

*Bài luyện tập.* Cho hàm số $y = \dfrac{x^2 + (2m-3)x + 3m + 5}{x-1}$ và điểm $P(2; -1)$. Tìm $m$ để hàm số có cực đại cực tiểu, đồng thời các điểm cực trị của đồ thị cùng với điểm $P$ tạo thành một tam giác nhọn tại đỉnh $P$.

### Câu II.2

*Tìm $m$ để phương trình sau có nghiệm thực:*

$$3\sqrt{x-1} + m\sqrt{x+1} = 2\sqrt[4]{x^2-1}.$$

**Lời giải.** ĐK: $x \ge 1$. Phương trình trên tương đương với $m\sqrt{x+1} = -3\sqrt{x-1} + 2\sqrt[4]{x^2-1}$.

Chia cả hai vế của PT cho $\sqrt{x+1} > 0$, ta được

$$m = -3\sqrt{\frac{x-1}{x+1}} + 2\sqrt[4]{\frac{x-1}{x+1}} \qquad (1)$$

Đặt $t = \sqrt[4]{\dfrac{x-1}{x+1}} = \sqrt[4]{1 - \dfrac{2}{x+1}}$. Vì $x \ge 1$ nên $0 \le t < 1$.

Từ (1), ta được $m = -3t^2 + 2t = g(t)$. Ta có $g'(t) = -6t + 2$; $g'(t) = 0$ khi $t = \dfrac{1}{3}$.

Lập bảng biến thiên của hàm $g(t)$ với $0 \le t < 1$ ta thấy $-1 < g(t) \le \dfrac{1}{3}$, suy ra $-1 < m \le \dfrac{1}{3}$. $\square$

*Nhận xét.*
1) Khi đặt điều kiện cho $t$, dễ mắc sai lầm là chỉ thấy $t \ge 0$ mà không thấy $0 \le t < 1$. Từ đó dẫn tới kết quả sai là $m \le \dfrac{1}{3}$ (!).
2) Khi gặp PT dạng $au^2 + buv + cv^2 = 0$, cách giải chung là: Nếu $v \neq 0$, chia cả hai vế của PT cho $v^2$, sau đó đặt $t = \dfrac{u}{v}$, ta được một PT bậc hai đối với $t$ (trường hợp $v = 0$ được xét riêng).
3) Nếu PT có dạng $m = f(t)$, thì PT này có nghiệm khi $m$ thuộc tập giá trị của HS $f(t)$.

*Bài luyện tập.* Biện luận số nghiệm của PT $\sqrt{x-1} + 4m\sqrt[4]{x^2 - 3x + 2} + (m+3)\sqrt{x-2} = 0$.

### Câu IV.1

*Tính diện tích của hình phẳng giới hạn bởi các đường $y = (e+1)x$, $y = (1+e^x)x$.*

**Lời giải.** PT $(e+1)x = (1+e^x)x \iff \left[\begin{array}{l} x = 0 \\ x = 1. \end{array}\right.$

Ta có

$$S = \int_0^1 \left|(e+1)x - (1+e^x)x\right| \, dx = \int_0^1 ex \, dx - \int_0^1 xe^x \, dx = I_1 - I_2.$$

Ta thấy $I_1 = \displaystyle\int_0^1 ex \, dx = \frac{e}{2}$.

Đặt $\begin{cases} u = x \\ dv = e^x dx \end{cases} \implies \begin{cases} du = dx \\ v = e^x. \end{cases}$ Tính được $I_2 = 1$, suy ra $S = \dfrac{e}{2} - 1$ (đvdt). $\square$

*Nhận xét.* Nếu HS dưới dấu tích phân có dạng $p(x)e^x$, trong đó $p(x)$ là một đa thức, thì ta giải bài toán bằng phương pháp tích phân từng phần với phép đặt $\begin{cases} u = p(x) \\ dv = e^x dx. \end{cases}$

*Bài luyện tập.* Tính diện tích của hình phẳng giới hạn bởi các đường $y = \dfrac{1}{e^{\sqrt{3x+1}}}; \, y = 0; \, x = 0; \, x = 1$.

### Câu IV.2

*Cho $x, y, z$ là các số thực dương thay đổi và thỏa mãn $xyz = 1$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{x^2(y+z)}{y\sqrt{y} + 2z\sqrt{z}} + \frac{y^2(z+x)}{z\sqrt{z} + 2x\sqrt{x}} + \frac{z^2(x+y)}{x\sqrt{x} + 2y\sqrt{y}}.$$

**Lời giải.** Áp dụng BĐT Cauchy cho hai số dương trên mỗi tử số, và từ $xyz = 1$, ta được

$$P \ge \frac{2x\sqrt{x}}{y\sqrt{y} + 2z\sqrt{z}} + \frac{2y\sqrt{y}}{z\sqrt{z} + 2x\sqrt{x}} + \frac{2z\sqrt{z}}{x\sqrt{x} + 2y\sqrt{y}} \qquad (1)$$

Đặt $a = x\sqrt{x}, b = y\sqrt{y}, c = z\sqrt{z}$ thì $a, b, c > 0$; $abc = 1$. BĐT (1) trở thành

$$P \ge \frac{2a}{b+2c} + \frac{2b}{c+2a} + \frac{2c}{a+2b} \qquad (2)$$

Áp dụng BĐT Bunyakovski cho hai bộ số $\left(\sqrt{a(b+2c)}; \sqrt{b(c+2a)}; \sqrt{c(a+2b)}\right)$ và $\left(\sqrt{\dfrac{a}{b+2c}}; \sqrt{\dfrac{b}{c+2a}}; \sqrt{\dfrac{c}{a+2b}}\right)$, ta được

$$(a+b+c)^2 \le 3(ab+bc+ca)\left(\frac{a}{b+2c} + \frac{b}{c+2a} + \frac{c}{a+2b}\right) \qquad (3)$$

Lại có $3(ab+bc+ca) \le (a+b+c)^2$, nên từ (3) suy ra

$$\frac{a}{b+2c} + \frac{b}{c+2a} + \frac{c}{a+2b} \ge 1 \qquad (4)$$

Từ (2) và (4), ta có $P \ge 2$. Từ đó $\min P = 2$ khi $x = y = z = 1$. $\square$

*Nhận xét.* Cái khó của bài toán ở chỗ khéo sử dụng BĐT Bunyakovski để chứng minh BĐT (4).

*Bài luyện tập.* Cho $a, b, c$ và $m, n$ là các số thực dương. Chứng minh rằng

$$\frac{a}{mb+nc} + \frac{b}{mc+na} + \frac{c}{ma+nb} \ge \frac{3}{m+n}.$$

### Câu Va.2

*Chứng minh rằng*

$$\frac{1}{2} C_{2n}^1 + \frac{1}{4} C_{2n}^3 + \frac{1}{6} C_{2n}^5 + \dots + \frac{1}{2n} C_{2n}^{2n-1} = \frac{2^{2n} - 1}{2n + 1}.$$

**Lời giải.** Ta gọi biểu thức trong vế trái là $S$. Xét đa thức $P(x) = (1+x)^{2n} = \displaystyle\sum_{k=0}^{2n} C_{2n}^k x^k$.

Lưu ý rằng nếu $k$ là số chẵn thì

$$\int_0^1 C_{2n}^k x^k \, dx - \int_{-1}^0 C_{2n}^k x^k \, dx = 0.$$

Khi $k$ lẻ thì

$$\int_0^1 C_{2n}^k x^k \, dx - \int_{-1}^0 C_{2n}^k x^k \, dx = \frac{2}{k+1} C_{2n}^k.$$

Từ đó

$$\int_0^1 P(x) \, dx - \int_{-1}^0 P(x) \, dx = 2\left(\frac{1}{2} C_{2n}^1 + \frac{1}{4} C_{2n}^3 + \frac{1}{6} C_{2n}^5 + \dots + \frac{1}{2n} C_{2n}^{2n-1}\right) = 2S.$$

Vậy

$$2S = \int_0^1 (1+x)^{2n} \, dx - \int_{-1}^0 (1+x)^{2n} \, dx = \frac{2^{2n+1} - 2}{2n+1}.$$

Ta được điều cần chứng minh. $\square$

*Nhận xét.*
1) Có thể xét $P(x) = (1+x)^{2n} - (1-x)^{2n}$, sau đó tính $\displaystyle\int_0^1 P(x) \, dx$ để suy ra kết quả.
2) Nếu phải tính tổng $C_{2n}^0 + \dfrac{1}{3} C_{2n}^2 + \dfrac{1}{5} C_{2n}^4 + \dots + \dfrac{1}{2n+1} C_{2n}^{2n}$ thì ta xét $P(x) = (1+x)^{2n} + (1-x)^{2n}$, sau đó tính $\displaystyle\int_0^1 P(x) \, dx$.

*Bài luyện tập.* Tính tổng

$$S = \frac{1}{2} C_{2n}^0 + \frac{1}{4} C_{2n}^2 + \frac{1}{6} C_{2n}^4 + \dots + \frac{1}{2n+2} C_{2n}^{2n}.$$
