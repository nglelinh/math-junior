---
layout: thtt_article
title: "Ứng dụng lượng giác trong chứng minh bất đẳng thức"
slug: "05-ung-dung-luong-giac-chung-minh-bat-dang-thuc"
section: "Phương pháp giải toán"
author: "Nguyễn Thanh Giang (GV THPT chuyên Hưng Yên, Hưng Yên)"
issue: 522
month: 12
year: 2020
magazine_pages: "13–21"
pages: "13–21"
lang: vi
permalink: /thtt/522/05-ung-dung-luong-giac-chung-minh-bat-dang-thuc/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/522/photos/sec-ppgt.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Một trong những phương pháp giải phương trình, hệ phương trình, chứng minh đẳng thức, bất đẳng thức (BĐT), tìm giá trị lớn nhất, giá trị nhỏ nhất (GTLN–GTNN), tính tích phân,... là chuyển các bài toán đại số về các bài toán lượng giác (phương pháp lượng giác hóa). Nội dung phương pháp này là từ các bài toán không chứa các yếu tố lượng giác, bằng phép biến đổi phù hợp ta có thể chuyển bài toán đại số sang bài toán lượng giác nhằm giúp ta tìm được lời giải ngắn gọn, độc đáo và thú vị. Trong chứng minh BĐT và tìm GTLN–GTNN, các bài toán có biến ràng buộc bởi một hệ thức cho trước thoạt nhìn ta nghĩ đó là bài toán đại số thuần túy nhưng nếu biết biến đổi linh hoạt điều kiện để chuyển bài toán về dạng lượng giác thì cách giải sẽ trở nên đơn giản hơn. Bài viết này giúp bạn đọc nhìn lại các bài toán chứng minh BĐT và tìm GTLN–GTNN (một loại bài tập khó trong chương trình) từ sách giáo khoa (SGK), sách bài tập (SBT) phổ thông đến các bài toán trong kỳ thi tuyển sinh Đại học (TS ĐH), kỳ thi học sinh giỏi môn toán trong và ngoài nước dưới con mắt lượng giác cũng như cách tạo ra các BĐT đại số từ những BĐT lượng giác.

---

### I. Một số kiến thức sử dụng trong bài viết

#### 1. Sử dụng dấu hiệu trong bài toán thích hợp để lượng giác hóa

Nếu trong bài toán có các biểu thức thường gặp:

- $\sqrt{a^2 - x^2}$, đặt: $\left[\begin{array}{l} x = a\cos\alpha \quad (0 \le \alpha \le \pi) \\ x = a\sin\alpha \quad \left(-\dfrac{\pi}{2} \le \alpha \le \dfrac{\pi}{2}\right); \end{array}\right.$
- $\sqrt{x^2 - a^2}$, đặt: $x = \dfrac{a}{\cos\alpha} \quad \left(0 \le \alpha < \dfrac{\pi}{2} \vee \pi \le \alpha < \dfrac{3\pi}{2}\right)$;
- $\sqrt{a^2 + x^2}$, đặt: $x = a\tan\alpha \quad \left(-\dfrac{\pi}{2} < \alpha < \dfrac{\pi}{2}\right)$;
- $\dfrac{x + y}{1 - xy}; \dfrac{x - y}{1 + xy}; \dfrac{2x}{1 - x^2}; \dfrac{2x}{1 + x^2}; \dfrac{1 - x^2}{1 + x^2}$, đặt: $\begin{cases} x = \tan\alpha \\ y = \tan\beta \end{cases} \left(-\dfrac{\pi}{2} < \alpha, \beta < \dfrac{\pi}{2}\right)$;
- Nếu $x$ thỏa mãn $\lvert x \rvert \le m \ (m > 0)$ thì đặt: $\left[\begin{array}{l} x = m\sin\alpha, \ \alpha \in \left[-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right] \\ x = m\cos\alpha, \ \alpha \in [0; \pi]; \end{array}\right.$
- Nếu $x, y$ thỏa mãn $a^2 x^2 + b^2 y^2 = c^2 \ (a, b, c > 0)$ thì đặt: $\begin{cases} x = \dfrac{c}{a}\sin\alpha \\ y = \dfrac{c}{b}\cos\alpha \end{cases} \ (0 \le \alpha \le 2\pi)$.

#### 2. Các kết quả chuyển đổi điều kiện về góc tam giác

Nếu bài toán cho $x, y, z$ dương thỏa mãn $xy + yz + zx = 1$ hoặc $x + y + z = xyz$ hoặc $x^2 + y^2 + z^2 + 2xyz = 1$ hoặc biến đổi đưa về ràng buộc đó thì sử dụng các kết quả sau kết hợp với các bất đẳng thức cơ bản trong tam giác.

**Kết quả 1.** *Với $x, y, z$ là các số thực dương thỏa mãn điều kiện $xy + yz + zx = 1$ khi đó:*  
*1.1. Tồn tại tam giác $ABC$ sao cho $x = \tan\dfrac{A}{2}; \ y = \tan\dfrac{B}{2}; \ z = \tan\dfrac{C}{2}$.*  
*1.2. Tồn tại tam giác nhọn $ABC$ sao cho $x = \cot A; \ y = \cot B; \ z = \cot C$.*

**Chứng minh 1.1.** Ta có: $x, y, z > 0 \Rightarrow \exists A, B, C \in (0; \pi)$ sao cho $x = \tan\dfrac{A}{2}; \ y = \tan\dfrac{B}{2}; \ z = \tan\dfrac{C}{2}$. Khi đó:
$$\tan\frac{A}{2}\tan\frac{B}{2} + \tan\frac{B}{2}\tan\frac{C}{2} + \tan\frac{C}{2}\tan\frac{A}{2} = 1$$
$$\Leftrightarrow \tan\frac{A}{2}\left(\tan\frac{B}{2} + \tan\frac{C}{2}\right) = 1 - \tan\frac{B}{2}\tan\frac{C}{2} \Leftrightarrow \tan\frac{A}{2} = \frac{1 - \tan\dfrac{B}{2}\tan\dfrac{C}{2}}{\tan\dfrac{B}{2} + \tan\dfrac{C}{2}}$$
$$\Leftrightarrow \tan\frac{A}{2} = \frac{1}{\tan\dfrac{B + C}{2}} = \cot\frac{B + C}{2} = \tan\left(\frac{\pi}{2} - \frac{B + C}{2}\right).$$
Vì $A, B, C \in (0; \pi)$ nên $A + B + C = \pi$. Suy ra $A, B, C$ là số đo ba góc tam giác.  
Chứng minh 1.2 tương tự (bạn đọc tự chứng minh).

**Kết quả 2.** *Với $x, y, z$ là các số thực dương thỏa mãn điều kiện $x + y + z = xyz$, khi đó:*  
*2.1. Tồn tại tam giác nhọn $ABC$ sao cho $x = \tan A; \ y = \tan B; \ z = \tan C$.*  
*2.2. Tồn tại tam giác $ABC$ sao cho $x = \cot\dfrac{A}{2}; \ y = \cot\dfrac{B}{2}; \ z = \cot\dfrac{C}{2}$.*

**Chứng minh 2.1.** Ta có: $x, y, z > 0 \Rightarrow \exists A, B, C \in \left(0; \dfrac{\pi}{2}\right)$ sao cho $x = \tan A; \ y = \tan B; \ z = \tan C$. Khi đó:
$$\tan A + \tan B + \tan C = \tan A \tan B \tan C \Leftrightarrow \tan A + \tan B = -\tan C(1 - \tan A \tan B)$$
$$\Leftrightarrow \frac{\tan A + \tan B}{1 - \tan A \tan B} = \tan(\pi - C) \Leftrightarrow \tan(A + B) = \tan(\pi - C) \Leftrightarrow A + B + C = \pi \text{ vì } A, B, C \in \left(0; \frac{\pi}{2}\right).$$
Suy ra $A, B, C$ là số đo ba góc tam giác. Chứng minh 2.2 tương tự (bạn đọc tự chứng minh).

**Kết quả 3.** *Cho $x, y, z$ là các số thực dương thỏa mãn $x^2 + y^2 + z^2 + 2xyz = 1$, khi đó:*  
*3.1. Tồn tại tam giác nhọn $ABC$ sao cho $x = \cos A; \ y = \cos B; \ z = \cos C$.*  
*3.2. Tồn tại tam giác $ABC$ sao cho $x = \sin\dfrac{A}{2}; \ y = \sin\dfrac{B}{2}; \ z = \sin\dfrac{C}{2}$.*

**Chứng minh 3.1.** Ta có: $x, y, z \in (0; 1) \Rightarrow \exists A, B, C \in \left(0; \dfrac{\pi}{2}\right)$ sao cho $x = \cos A; \ y = \cos B; \ z = \cos C$. Khi đó:
$$\cos^2 A + \cos^2 B + \cos^2 C + 2\cos A \cos B \cos C = 1$$
$$\Leftrightarrow \frac{1 + \cos 2A}{2} + \frac{1 + \cos 2B}{2} + \cos^2 C + 2\cos A \cos B \cos C = 1$$
$$\Leftrightarrow \cos(A + B)\cos(A - B) + \cos^2 C + [\cos(A + B) + \cos(A - B)]\cos C = 0$$
$$\Leftrightarrow \cos C[\cos C + \cos(A + B)] + [\cos C + \cos(A + B)]\cos(A - B) = 0$$
$$\Leftrightarrow [\cos C + \cos(A - B)][\cos C + \cos(A + B)] = 0$$
$$\Leftrightarrow \cos\frac{A + B + C}{2} \cdot \cos\frac{A + B - C}{2} \cdot \cos\frac{B + C - A}{2} \cdot \cos\frac{C + A - B}{2} = 0$$
$$\Leftrightarrow \cos\frac{A + B + C}{2} = 0 \quad \left(\text{vì } \cos\frac{A + B - C}{2}, \cos\frac{B + C - A}{2}, \cos\frac{C + A - B}{2} > 0\right).$$
Vì $A, B, C \in \left(0; \dfrac{\pi}{2}\right)$ nên $A + B + C = \pi$. Suy ra $A, B, C$ là số đo ba góc tam giác.  
Chứng minh 3.2 (bạn đọc tự chứng minh).

---

### II. Một số thí dụ

**Thí dụ 1.**  
1) *Cho $x^2 + y^2 = 1$, chứng minh rằng: $\lvert x + 2y \rvert \le \sqrt{5}$.*  
2) *Cho $x, y$ thỏa mãn $3x + 4y = 7$. Chứng minh rằng: $x^2 + y^2 \ge \dfrac{49}{25}$.*  
*(Bài tập 4.23, trang 105, SBT Đại số 10 nâng cao)*

**Lời giải.**  
1) Ta có: $x^2 + y^2 = 1$ do đó đặt $\begin{cases} x = \cos t \\ y = \sin t \end{cases} \ (t \in [0; 2\pi])$. Ta có:
$$\lvert x + 2y \rvert = \lvert \cos t + 2\sin t \rvert = \sqrt{5}\left\lvert \frac{1}{\sqrt{5}}\cos t + \frac{2}{\sqrt{5}}\sin t \right\rvert = \sqrt{5}\lvert \sin(\alpha + t) \rvert \le \sqrt{5}$$
(với $\sin\alpha = \dfrac{1}{\sqrt{5}}; \ \cos\alpha = \dfrac{2}{\sqrt{5}}$).

2) Ta có:
$$7 = 3x + 4y = 5\sqrt{x^2 + y^2}\left(\frac{3}{5} \cdot \frac{x}{\sqrt{x^2 + y^2}} + \frac{4}{5} \cdot \frac{y}{\sqrt{x^2 + y^2}}\right).$$
Đặt $\begin{cases} \sin\alpha = \dfrac{3}{5} \\ \cos\alpha = \dfrac{4}{5} \end{cases}$ và $\begin{cases} \sin\beta = \dfrac{x}{\sqrt{x^2 + y^2}} \\ \cos\beta = \dfrac{y}{\sqrt{x^2 + y^2}} \end{cases}$ với $\alpha, \beta \in [0; 2\pi]$. Khi đó:
$$7 = 5\sqrt{x^2 + y^2}\cos(\alpha - \beta) \le 5\sqrt{x^2 + y^2} \Rightarrow x^2 + y^2 \ge \frac{49}{25}.$$

**Thí dụ 2.**  
1) *Tìm GTLN và GTNN của biểu thức $A = \sqrt{x - 1} + \sqrt{4 - x}$.* *(Bài tập 17, trang 112, SGK Đại số 10 nâng cao)*  
2) *Tìm GTLN–GTNN của hàm số $f(x) = x + \sqrt{4 - x^2}$.* *(Bài tập 27b, trang 24, SGK Giải tích 12 nâng cao)*

**Lời giải.**  
1) ĐK: $1 \le x \le 4$. Ta có: $(\sqrt{x - 1})^2 + (\sqrt{4 - x})^2 = 3$, do đó đặt:
$$\begin{cases} \sqrt{x - 1} = \sqrt{3}\cos\alpha \\ \sqrt{4 - x} = \sqrt{3}\sin\alpha \end{cases} \quad \left(\alpha \in \left[0; \frac{\pi}{2}\right]\right).$$
Khi đó: $A = \sqrt{3}(\cos\alpha + \sin\alpha) = \sqrt{6}\sin\left(\alpha + \dfrac{\pi}{4}\right)$. Vì $\alpha \in \left[0; \dfrac{\pi}{2}\right] \Rightarrow \dfrac{\sqrt{2}}{2} \le \sin\left(\alpha + \dfrac{\pi}{4}\right) \le 1 \Rightarrow \sqrt{3} \le A \le \sqrt{6}$.

Vậy $\max A = \sqrt{6}$ khi $\alpha = \dfrac{\pi}{4}$ hay $x = \dfrac{5}{2}$; $\min A = \sqrt{3}$ khi $\alpha = 0$ hay $x = 4$ (hoặc $\alpha = \dfrac{\pi}{2}$ hay $x = 1$).

2) TXĐ: $D = [-2; 2]$. Đặt $x = 2\sin\alpha \ \left(\alpha \in \left[-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right]\right)$, ta có:
$$f(\alpha) = 2\sin\alpha + \sqrt{4 - 4\sin^2\alpha} = 2\sin\alpha + 2\cos\alpha = 2\sqrt{2}\sin\left(\alpha + \frac{\pi}{4}\right).$$
Vì $\alpha \in \left[-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right] \Rightarrow \alpha + \dfrac{\pi}{4} \in \left[-\dfrac{\pi}{4}; \dfrac{3\pi}{4}\right] \Rightarrow -2 \le f(\alpha) \le 2\sqrt{2}$.

Vậy $\max f(x) = \max f(\alpha) = 2\sqrt{2}$ khi $\alpha = \dfrac{\pi}{4}$ hay $x = \sqrt{2}$; $\min f(x) = \min f(\alpha) = -2$ khi $\alpha = -\dfrac{\pi}{2}$ hay $x = -2$.

**Thí dụ 3.** *Chứng minh rằng nếu $\lvert a \rvert \le 1$ và $n$ là số nguyên dương ta có: $(1 + a)^n + (1 - a)^n \le 2^n$.* *(TS ĐH Kiến trúc TP. Hồ Chí Minh năm 1993)*

**Lời giải.** Đặt $a = \cos t, \ t \in [0; \pi]$, khi đó:
$$(1 + a)^n + (1 - a)^n = (1 + \cos t)^n + (1 - \cos t)^n = 2^n\left(\cos^{2n}\frac{t}{2} + \sin^{2n}\frac{t}{2}\right) \le 2^n\left(\cos^2\frac{t}{2} + \sin^2\frac{t}{2}\right) = 2^n$$
(vì $\cos^2\dfrac{t}{2} \le 1 \Rightarrow \cos^{2n}\dfrac{t}{2} \le \cos^2\dfrac{t}{2}$; $\sin^2\dfrac{t}{2} \le 1 \Rightarrow \sin^{2n}\dfrac{t}{2} \le \sin^2\dfrac{t}{2}$).

**Thí dụ 4.** *Cho hàm số $y = f(x) = x + \sqrt{1 - x^2} - a$. Tìm $a$ để hàm số không nhận giá trị dương với mọi $x$ thuộc tập xác định.* *(TS ĐH Y Hà Nội năm 1996)*

**Lời giải.** TXĐ: $D = [-1; 1]$. Đặt $x = \cos\alpha \ (\alpha \in [0; \pi])$, ta có:
$$f(\alpha) = \cos\alpha + \sqrt{1 - \cos^2\alpha} - a = \cos\alpha + \sin\alpha - a = \sqrt{2}\sin\left(\alpha + \frac{\pi}{4}\right) - a.$$
$f(x) \le 0, \forall x$ khi $f(\alpha) \le 0, \forall \alpha \in [0; \pi]$ hay $\sqrt{2}\sin\left(\alpha + \dfrac{\pi}{4}\right) - a \le 0, \forall \alpha \in [0; \pi]$
$$\Leftrightarrow \sin\left(\alpha + \frac{\pi}{4}\right) \le \frac{a}{\sqrt{2}}, \forall \alpha \in [0; \pi] \Leftrightarrow 1 \le \frac{a}{\sqrt{2}}.$$
Vậy $a \ge \sqrt{2}$.

**Thí dụ 5.** *Trong các nghiệm $(x, y, z, t)$ của hệ $\begin{cases} x^2 + y^2 = 9 \\ z^2 + t^2 = 16 \\ xt + yz \ge 12, \end{cases}$ tìm nghiệm để $P = x + z$ lớn nhất?* *(TS ĐH khối A năm 1987)*

**Lời giải.** Ta có: $\begin{cases} x^2 + y^2 = 9 \\ z^2 + t^2 = 16 \end{cases}$, do đó đặt: $\begin{cases} x = 3\cos\alpha \\ y = 3\sin\alpha \end{cases}$ và $\begin{cases} z = 4\cos\beta \\ t = 4\sin\beta \end{cases} \ (\alpha, \beta \in [0; 2\pi])$.

Lại có: $xt + yz = 12\sin\beta\cos\alpha + 12\sin\alpha\cos\beta = 12\sin(\alpha + \beta) \ge 12 \Leftrightarrow \sin(\alpha + \beta) = 1 \Leftrightarrow \beta = \dfrac{\pi}{2} - \alpha + k2\pi \ (k \in \mathbb{Z}) \Rightarrow \cos\beta = \sin\alpha$.

Khi đó:
$$x + z = 3\cos\alpha + 4\cos\beta = 3\cos\alpha + 4\sin\alpha = 5\left(\frac{3}{5}\cos\alpha + \frac{4}{5}\sin\alpha\right) = 5\sin(\gamma + \alpha) \le 5$$
(với $\sin\gamma = \dfrac{3}{5}; \ \cos\gamma = \dfrac{4}{5}$).

$\max(x + z) = 5 \Leftrightarrow \sin(\gamma + \alpha) = 1 \Leftrightarrow \alpha = \dfrac{\pi}{2} - \gamma + n2\pi$.

Ta tính được: $x = 3\cos\alpha = 3\sin\gamma = \dfrac{9}{5}$; $y = 3\sin\alpha = 3\cos\gamma = \dfrac{12}{5}$; $z = 4\cos\beta = 4\sin\alpha = 4\cos\gamma = \dfrac{16}{5}$; $t = 4\sin\beta = 4\cos\alpha = 4\sin\gamma = \dfrac{12}{5}$.

Vậy $(x, y, z, t) = \left(\dfrac{9}{5}; \dfrac{12}{5}; \dfrac{16}{5}; \dfrac{12}{5}\right)$.

**Thí dụ 6.** *Cho $\begin{cases} a, b \ge 0 \\ a + b = 1. \end{cases}$ Chứng minh rằng: $\dfrac{2}{3} \le \dfrac{a}{1 + b} + \dfrac{b}{1 + a} \le 1$. Dấu bằng xảy ra khi nào?* *(TS ĐH Tổng hợp TP. Hồ Chí Minh 1996)*

**Lời giải.** Đặt $\begin{cases} a = \cos^2\alpha \\ b = \sin^2\alpha \end{cases} \ \left(\alpha \in \left[0; \dfrac{\pi}{2}\right]\right)$.

Khi đó:
$$\frac{a}{1 + b} + \frac{b}{1 + a} = \frac{\cos^2\alpha}{1 + \sin^2\alpha} + \frac{\sin^2\alpha}{1 + \cos^2\alpha} = \frac{2 - \dfrac{1}{2}\sin^2 2\alpha}{2 + \dfrac{1}{4}\sin^2 2\alpha} \le 1.$$
Dấu "$=$" xảy ra $\Leftrightarrow \sin 2\alpha = 0 \Rightarrow (a; b) \in \{(0; 1); (1; 0)\}$.

Lại có:
$$\frac{a}{1 + b} + \frac{b}{1 + a} - \frac{2}{3} = \frac{2 - \dfrac{1}{2}\sin^2 2\alpha}{2 + \dfrac{1}{4}\sin^2 2\alpha} - \frac{2}{3} = \frac{2 - 2\sin^2 2\alpha}{3\left(2 + \dfrac{1}{4}\sin^2 2\alpha\right)} \ge 0 \Rightarrow \frac{a}{1 + b} + \frac{b}{1 + a} \ge \frac{2}{3}.$$
Dấu "$=$" xảy ra $\Leftrightarrow \sin 2\alpha = 1 \Leftrightarrow a = b = \dfrac{1}{2}$.

**Thí dụ 7.** *Cho $x, y > 0$ với $x + y \le 1$. Tìm GTNN của biểu thức $Q = \dfrac{1}{x^2 + y^2} + \dfrac{1}{xy} + 4xy$.* *(TS ĐH Ngoại thương 1995)*

**Lời giải.** Đặt $\begin{cases} x = m\cos^2\alpha \\ y = m\sin^2\alpha \end{cases} \ \left(\alpha \in \left(0; \dfrac{\pi}{2}\right), m > 0\right) \Rightarrow m \le 1$. Ta có:
$$Q = \frac{1}{x^2 + y^2} + \frac{3}{4xy} + 4xy + \frac{1}{4xy} \ge \frac{1}{x^2 + y^2} + \frac{3}{4xy} + 2$$
$$\Rightarrow Q \ge \frac{1}{m^2(\cos^4\alpha + \sin^4\alpha)} + \frac{3}{4m^2\sin^2\alpha\cos^2\alpha} + 2 \ge \frac{1}{1 - \dfrac{1}{2}\sin^2 2\alpha} + \frac{3}{\sin^2 2\alpha} + 2$$
$$= \frac{6 - \sin^2 2\alpha}{(2 - \sin^2 2\alpha)\sin^2 2\alpha} + 2 \ge 8 - \sin^2 2\alpha \ge 7.$$
Do đó $\min Q = 7 \Leftrightarrow \begin{cases} m = 1 \\ \sin 2\alpha = 1 \end{cases} \Leftrightarrow x = y = \dfrac{1}{2}$.

**Thí dụ 8.** *Chứng minh rằng với mọi số thực dương $x, y, z$ thỏa mãn $x(x + y + z) = 3yz \ (1)$ thì*
$$(x + y)^3 + (x + z)^3 + 3(x + y)(y + z)(z + x) \le 5(y + z)^3 \quad (*).$$
*(TS ĐH khối A năm 2009)*

**Lời giải.** Xét $a, b, c$ dương thỏa mãn $\begin{cases} a = y + z \\ b = z + x \\ c = x + y \end{cases} \Rightarrow a, b, c$ là số đo 3 cạnh của $\triangle ABC$ và $\begin{cases} x = \dfrac{b + c - a}{2} \\ y = \dfrac{a + c - b}{2} \\ z = \dfrac{a + b - c}{2}. \end{cases}$ Khi đó (1) trở thành:
$$\frac{b + c - a}{2} \cdot \frac{a + b + c}{2} = 3 \cdot \frac{a + c - b}{2} \cdot \frac{a + b - c}{2} \Leftrightarrow a^2 = b^2 + c^2 - bc.$$
Lại có: $a^2 = b^2 + c^2 - 2bc\cos A$ nên $\cos A = \dfrac{1}{2} \Rightarrow A = \dfrac{\pi}{3}$. Khi đó:
$$(*) \Leftrightarrow b^3 + c^3 + 3abc \le 5a^3 \Leftrightarrow a(b + c) + 3bc \le 5a^2$$
$$\Leftrightarrow \sin A(\sin B + \sin C) + 3\sin B\sin C \le 5\sin^2 A \Leftrightarrow 2\sqrt{3}(\sin B + \sin C) + 12\sin B\sin C \le 15.$$
Ta chứng minh được: $\sin B + \sin C \le 2\cos\dfrac{A}{2} = \sqrt{3}$; $\sin B\sin C \le \dfrac{(\sin B + \sin C)^2}{4} \le \dfrac{3}{4}$, suy ra đpcm.

**Thí dụ 9.** *Cho $x, y, z > 0$ thỏa mãn $x + y + z = 1$. Chứng minh rằng $x^2 + y^2 + z^2 + 2\sqrt{3xyz} \le 1$.* *(Poland 1999)*

**Lời giải.** Ta có: $x + y + z = 1 \Leftrightarrow \sqrt{\dfrac{yz}{x}} \cdot \sqrt{\dfrac{zx}{y}} + \sqrt{\dfrac{zx}{y}} \cdot \sqrt{\dfrac{xy}{z}} + \sqrt{\dfrac{xy}{z}} \cdot \sqrt{\dfrac{yz}{x}} = 1$.

Sử dụng kết quả 1.1, tồn tại tam giác $ABC$ thỏa mãn:
$$\begin{cases} \sqrt{\dfrac{yz}{x}} = \tan\dfrac{A}{2} \\ \sqrt{\dfrac{zx}{y}} = \tan\dfrac{B}{2} \\ \sqrt{\dfrac{xy}{z}} = \tan\dfrac{C}{2} \end{cases} \quad (A, B, C \in (0; \pi)).$$
Khi đó, BĐT cần chứng minh tương đương với
$$\tan^2\frac{A}{2}\tan^2\frac{B}{2} + \tan^2\frac{B}{2}\tan^2\frac{C}{2} + \tan^2\frac{C}{2}\tan^2\frac{A}{2} + 2\sqrt{3}\tan\frac{A}{2}\tan\frac{B}{2}\tan\frac{C}{2} \le 1$$
$$\Leftrightarrow \left(\tan\frac{A}{2}\tan\frac{B}{2} + \tan\frac{B}{2}\tan\frac{C}{2} + \tan\frac{C}{2}\tan\frac{A}{2}\right)^2 + 2\sqrt{3}\tan\frac{A}{2}\tan\frac{B}{2}\tan\frac{C}{2}$$
$$\le 1 + 2\tan\frac{A}{2}\tan\frac{B}{2}\tan\frac{C}{2}\left(\tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2}\right)$$
$$\Leftrightarrow \tan\frac{A}{2} + \tan\frac{B}{2} + \tan\frac{C}{2} \ge \sqrt{3}.$$
Đây là BĐT cơ bản trong tam giác, bạn đọc tự chứng minh.

**Thí dụ 10.** *Cho các số thực dương $a, b, c$ thỏa mãn $abc + a + c = b$. Tìm GTLN của biểu thức*
$$P = \frac{2}{a^2 + 1} - \frac{2}{b^2 + 1} + \frac{3}{c^2 + 1}.$$
*(Việt Nam 1998)*

**Lời giải.** Ta có: $abc + a + c = b \Leftrightarrow ac + a \cdot \dfrac{1}{b} + c \cdot \dfrac{1}{b} = 1$.

Sử dụng kết quả 1.1, tồn tại tam giác $ABC$ với $a = \tan\dfrac{A}{2}$, $\dfrac{1}{b} = \tan\dfrac{B}{2}$, $c = \tan\dfrac{C}{2}$. Khi đó:
$$P = \frac{2}{1 + \tan^2\dfrac{A}{2}} - \frac{2}{1 + \cot^2\dfrac{B}{2}} + \frac{3}{1 + \tan^2\dfrac{C}{2}} = 2\cos^2\frac{A}{2} - 2\sin^2\frac{B}{2} + 3\cos^2\frac{C}{2}$$
$$= -3\sin^2\frac{C}{2} + 2\sin\frac{C}{2}\cos\frac{A - B}{2} + 3 = 3 + \frac{1}{3}\cos^2\frac{A - B}{2} - 3\left(\sin\frac{C}{2} - \frac{1}{3}\cos\frac{A - B}{2}\right)^2 \le \frac{10}{3}.$$
$\max P = \dfrac{10}{3}$ khi $\begin{cases} A = B \\ \sin\dfrac{C}{2} = \dfrac{1}{3} \end{cases}$ hay $a = \dfrac{\sqrt{2}}{2}; \ b = \sqrt{2}; \ c = \dfrac{\sqrt{2}}{4}$.

**Thí dụ 11.** *Cho ba số thực dương $x, y, z$ thay đổi thỏa mãn $xy = 1 + z(x + y)$. Tìm giá trị lớn nhất của biểu thức $P = \dfrac{2xy(xy + 1)}{(1 + x^2)(1 + y^2)} + \dfrac{z}{1 + z^2}$.* *(Đề thi HSG tỉnh Hưng Yên năm 2014)*

**Lời giải.** Ta có: $xy = 1 + z(x + y) \Leftrightarrow \dfrac{1}{z} = \dfrac{1}{xyz} + \dfrac{1}{y} + \dfrac{1}{x}$.

Đặt $a = \dfrac{1}{x}; \ b = \dfrac{1}{y}; \ c = \dfrac{1}{z}$, ta có: $c = abc + a + b \Leftrightarrow ab + b \cdot \dfrac{1}{c} + a \cdot \dfrac{1}{c} = 1$.

Theo kết quả 1.1, ta có tam giác $ABC$ thỏa mãn $a = \tan\dfrac{A}{2}$, $b = \tan\dfrac{B}{2}$, $\dfrac{1}{c} = \tan\dfrac{C}{2} \ (A, B, C \in (0; \pi))$.

Khi đó:
$$P = \frac{2(1 + ab)}{(1 + a^2)(1 + b^2)} + \frac{c}{1 + c^2} \le \frac{2 + a^2 + b^2}{(1 + a^2)(1 + b^2)} + \frac{c}{1 + c^2} = \frac{1}{1 + a^2} + \frac{1}{1 + b^2} + \frac{c}{1 + c^2}$$
(dấu "$=$" xảy ra $\Leftrightarrow a = b$).
$$\Rightarrow P \le \frac{1}{1 + \tan^2\dfrac{A}{2}} + \frac{1}{1 + \tan^2\dfrac{B}{2}} + \frac{\tan\dfrac{C}{2}}{1 + \tan^2\dfrac{C}{2}} = \cos^2\frac{A}{2} + \cos^2\frac{B}{2} + \frac{1}{2}\sin C$$
$$\Rightarrow P \le 1 + \frac{1}{2}(\cos A + \cos B + \sin C).$$
Ta có: $\cos A + \cos B \le 2\cos\dfrac{A + B}{2}$ (dấu "$=$" xảy ra $\Leftrightarrow \cos\dfrac{A - B}{2} = 1 \Leftrightarrow A = B$);
$$\sin C + \sin\frac{\pi}{3} \le 2\cos\frac{C - \dfrac{\pi}{3}}{2} \quad \left(\text{dấu "$=$" xảy ra } \Leftrightarrow \sin\frac{C + \dfrac{\pi}{3}}{2} = 1 \Leftrightarrow C = \frac{2\pi}{3}\right);$$
$$\cos\frac{A + B}{2} + \cos\frac{C - \dfrac{\pi}{3}}{2} \le 2\cos\frac{A + B + C - \dfrac{\pi}{3}}{4} = \sqrt{3} \quad \left(\text{dấu "$=$" xảy ra } \Leftrightarrow \cos\frac{A + B - C + \dfrac{\pi}{3}}{4} = 1\right)$$
$$\Rightarrow \cos A + \cos B + \sin C \le \frac{3\sqrt{3}}{2}.$$
Do đó: $P \le \dfrac{4 + 3\sqrt{3}}{4}$; dấu "$=$" xảy ra $\Leftrightarrow \begin{cases} A = B = \dfrac{\pi}{6} \\ C = \dfrac{2\pi}{3} \end{cases}$, tức là khi $\begin{cases} a = b = 2 - \sqrt{3} \\ c = \dfrac{\sqrt{3}}{3} \end{cases}$ hay $\begin{cases} x = y = 2 + \sqrt{3} \\ z = \sqrt{3}. \end{cases}$

Vậy $\max P = \dfrac{4 + 3\sqrt{3}}{4}$ khi $\begin{cases} x = y = 2 + \sqrt{3} \\ z = \sqrt{3}. \end{cases}$

**Thí dụ 12.** *Cho ba số dương $a, b, c$ thỏa mãn hệ thức: $a + b + c + 1 = 4abc$. Chứng minh rằng:*
$$\frac{1}{\sqrt{ab}} + \frac{1}{\sqrt{bc}} + \frac{1}{\sqrt{ca}} \le 3.$$

**Lời giải.** Giả thiết tương đương với: $\dfrac{1}{4bc} + \dfrac{1}{4ca} + \dfrac{1}{4ab} + \dfrac{1}{4abc} = 1$. Với $x, y, z$ dương, ta đặt: $x = \dfrac{1}{2\sqrt{bc}}$, $y = \dfrac{1}{2\sqrt{ca}}$, $z = \dfrac{1}{2\sqrt{ab}}$.

Ta đưa giả thiết trở thành $x^2 + y^2 + z^2 + 2xyz = 1$. Sử dụng kết quả 3.1, tồn tại tam giác nhọn $ABC$ thỏa mãn: $\begin{cases} x = \cos A \\ y = \cos B \\ z = \cos C. \end{cases}$

BĐT cần chứng minh tương đương với $\cos A + \cos B + \cos C \le \dfrac{3}{2}$. Đây là BĐT cơ bản trong tam giác, bạn đọc tự chứng minh.

**Thí dụ 13.** *Cho $x, y, z > 1$ thỏa mãn hệ thức $\dfrac{1}{x} + \dfrac{1}{y} + \dfrac{1}{z} = 2$. Chứng minh rằng:*
$$\sqrt{x - 1} + \sqrt{y - 1} + \sqrt{z - 1} \le \sqrt{x + y + z}.$$
*(Iran 1997)*

**Lời giải.** Với $a, b, c > 0$, ta đặt: $\begin{cases} x = a + 1 \\ y = b + 1 \\ z = c + 1. \end{cases}$ Khi đó, giả thiết tương đương với $ab + bc + ca + 2abc = 1$ và BĐT cần chứng minh trở thành:
$$\sqrt{a} + \sqrt{b} + \sqrt{c} \le \sqrt{a + b + c + 3}.$$
Theo kết quả 3.2, tồn tại tam giác $ABC$ sao cho: $ab = \sin^2\dfrac{A}{2}$, $bc = \sin^2\dfrac{B}{2}$, $ca = \sin^2\dfrac{C}{2}$.

Khi đó, BĐT cần chứng minh trở thành:
$$\sin\frac{A}{2} + \sin\frac{B}{2} + \sin\frac{C}{2} \le \frac{3}{2}.$$
Đây là BĐT cơ bản trong tam giác, bạn đọc tự chứng minh.

**Thí dụ 14.** *Cho các số $a, b, c$ dương thỏa mãn $ab + bc + ca = abc$. Chứng minh rằng:*
$$\frac{a}{a + bc} + \sqrt{3}\left(\frac{b}{b + ca} + \frac{c}{c + ab}\right) \ge \frac{4\sqrt{3} - 3}{4}.$$
*Dấu "$=$" xảy ra khi nào?*

**Lời giải.** Ta có: $ab + bc + ca = abc \Leftrightarrow \sqrt{\dfrac{bc}{a}} + \sqrt{\dfrac{ca}{b}} + \sqrt{\dfrac{ab}{c}} = \sqrt{\dfrac{bc}{a}} \cdot \sqrt{\dfrac{ca}{b}} \cdot \sqrt{\dfrac{ab}{c}}$.

Sử dụng kết quả 2.1, tồn tại tam giác $ABC$ nhọn thỏa mãn $\sqrt{\dfrac{bc}{a}} = \tan A$, $\sqrt{\dfrac{ca}{b}} = \tan B$, $\sqrt{\dfrac{ab}{c}} = \tan C$, $A, B, C \in \left(0; \dfrac{\pi}{2}\right)$. Khi đó:
$$P = \frac{1}{1 + \dfrac{bc}{a}} + \sqrt{3}\left(\frac{1}{1 + \dfrac{ca}{b}} + \frac{1}{1 + \dfrac{ab}{c}}\right) = \frac{1}{1 + \tan^2 A} + \sqrt{3}\left(\frac{1}{1 + \tan^2 B} + \frac{1}{1 + \tan^2 C}\right)$$
$$= \cos^2 A + \sqrt{3}(\cos^2 B + \cos^2 C) = \frac{1}{2}[\cos 2A + \sqrt{3}(\cos 2B + \cos 2C)] + \frac{1}{2} + \sqrt{3}.$$
Xét $Q = \cos 2A + \sqrt{3}(\cos 2B + \cos 2C) = 2\cos^2 A - 1 + 2\sqrt{3}\cos(B + C)\cos(B - C)$
$$= 2\cos^2 A - 1 - 2\sqrt{3}\cos A\cos(B - C) = 2\left[\cos A - \frac{\sqrt{3}}{2}\cos(B - C)\right]^2 - \frac{3}{2}\cos^2(B - C) - 1 \ge -\frac{3}{2}\cos^2(B - C) - 1 \ge -\frac{5}{2}$$
$$\Rightarrow P \ge \frac{4\sqrt{3} - 3}{4}.$$
Dấu "$=$" xảy ra khi $\begin{cases} A = \dfrac{\pi}{6} \\ B = C = \dfrac{5\pi}{12} \end{cases} \Rightarrow \begin{cases} a = 7 + 2\sqrt{3} \\ b = c = \dfrac{3 + 2\sqrt{3}}{3}. \end{cases}$

**Thí dụ 15.** *Cho $a, b, c$ là các số dương thỏa mãn: $\dfrac{1}{a} + \dfrac{1}{2b} + \dfrac{1}{3c} = 6$. Chứng minh rằng:*
$$\frac{a}{a + 36bc} \cdot \frac{b}{b + 9ca} \cdot \sqrt{\frac{c}{c + 4ab}} \le \frac{1}{27} \quad (1).$$

**Lời giải.** Từ giả thiết ta có:
$$6\sqrt{\frac{bc}{a}} \cdot 3\sqrt{\frac{ca}{b}} \cdot 2\sqrt{\frac{ab}{c}} = 6\sqrt{\frac{bc}{a}} + 3\sqrt{\frac{ca}{b}} + 2\sqrt{\frac{ab}{c}}.$$
Theo kết quả 2.2, tồn tại $A, B, C$ là ba góc tam giác thỏa mãn $\dfrac{36bc}{a} = \cot^2\dfrac{A}{2}$, $\dfrac{9ca}{b} = \cot^2\dfrac{B}{2}$, $\dfrac{4ab}{c} = \cot^2\dfrac{C}{2}$, $(A, B, C \in (0; \pi))$. Khi đó:
$$\text{VT}(1) = \frac{1}{1 + \dfrac{36bc}{a}} \cdot \frac{1}{1 + \dfrac{9ca}{b}} \cdot \sqrt{\frac{1}{1 + \dfrac{4ab}{c}}} = \frac{1}{1 + \cot^2\dfrac{A}{2}} \cdot \frac{1}{1 + \cot^2\dfrac{B}{2}} \cdot \sqrt{\frac{1}{1 + \cot^2\dfrac{C}{2}}}$$
$$= \sin^2\frac{A}{2}\sin^2\frac{B}{2}\sin\frac{C}{2} = \frac{1}{4}\left(\cos\frac{A - B}{2} - \cos\frac{A + B}{2}\right)^2 \sin\frac{C}{2} = \frac{1}{4}\left(\cos\frac{A - B}{2} - \sin\frac{C}{2}\right)^2 \sin\frac{C}{2}$$
$$\le \frac{1}{4}\left(1 - \sin\frac{C}{2}\right)^2 \sin\frac{C}{2} = \frac{1}{8}\left(1 - \sin\frac{C}{2}\right)\left(1 - \sin\frac{C}{2}\right) 2\sin\frac{C}{2} \le \frac{1}{8}\left(\frac{\left(1 - \sin\dfrac{C}{2}\right) + \left(1 - \sin\dfrac{C}{2}\right) + 2\sin\dfrac{C}{2}}{3}\right)^3 = \frac{1}{27}.$$

---

### III. Sử dụng bất đẳng thức cơ bản trong tam giác và các kết quả 1, 2, 3, chẳng hạn kết quả 1, tạo các bài toán bất đẳng thức đại số mới

1) Sử dụng BĐT $\cos A + \cos B \le 2\sin\dfrac{C}{2}$ ta có bài toán:  
**Bài toán 1.** *Với $x, y, z$ là các số thực dương thỏa mãn điều kiện $xy + yz + zx = 1$. Chứng minh rằng:*
$$\frac{1 - x^2}{1 + x^2} + \frac{1 - y^2}{1 + y^2} \le \frac{2z}{\sqrt{1 + z^2}}.$$

2) Sử dụng BĐT $\cos A + \cos B + \cos C \le \dfrac{3}{2}$ ta có bài toán:  
**Bài toán 2.** *Với $x, y, z$ là các số thực dương thỏa mãn điều kiện $xy + yz + zx = 1$. Chứng minh rằng:*
$$\frac{1 - x^2}{1 + x^2} + \frac{1 - y^2}{1 + y^2} + \frac{1 - z^2}{1 + z^2} \le \frac{3}{2}.$$

3) Sử dụng BĐT $\sin A + \sin B + \sin C \le \dfrac{3\sqrt{3}}{2}$, ta có bài toán:  
**Bài toán 3.** *Với $x, y, z$ là các số thực dương thỏa mãn điều kiện $xy + yz + zx = 1$. Chứng minh rằng:*
$$\frac{2x}{1 + x^2} + \frac{2y}{1 + y^2} + \frac{2z}{1 + z^2} \le \frac{3\sqrt{3}}{2}.$$

4) Sử dụng BĐT $\cos A + \cos B + \cos C \le \sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2}$, ta có bài toán:  
**Bài toán 4.** *Với $x, y, z$ là các số thực dương thỏa mãn điều kiện $xy + yz + zx = 1$. Chứng minh rằng:*
$$\frac{1 - x^2}{1 + x^2} + \frac{1 - y^2}{1 + y^2} + \frac{1 - z^2}{1 + z^2} \le \frac{x}{\sqrt{1 + x^2}} + \frac{y}{\sqrt{1 + y^2}} + \frac{z}{\sqrt{1 + z^2}}.$$

5) Sử dụng BĐT $\tan A + \tan B + \tan C \ge 3\sqrt{3}$, tam giác $ABC$ nhọn, ta có bài toán:  
**Bài toán 5.** *Với $x, y, z$ là các số thực dương thỏa mãn điều kiện $xy + yz + zx = 1$ và $xyz + x + y + z < 2$ (hay $x, y, z < 1$), chứng minh rằng:*
$$\frac{2x}{1 - x^2} + \frac{2y}{1 - y^2} + \frac{2z}{1 - z^2} \ge 3\sqrt{3}.$$

*Từ các bất đẳng thức lượng giác khó hơn ta có thể xây dựng các BĐT đại số khó hơn:*

6) Từ BĐT $\dfrac{35}{4} + 2\sin\dfrac{A}{2}\sin\dfrac{B}{2}\sin\dfrac{C}{2} \le \cot^2\dfrac{A}{2} + \cot^2\dfrac{B}{2} + \cot^2\dfrac{C}{2}$, ta có bài toán:  
**Bài toán 6.** *Với $x, y, z$ là các số thực dương thỏa mãn điều kiện $xy + yz + zx = 1$. Chứng minh rằng:*
$$\frac{35}{4} + \frac{2xyz}{\sqrt{(1 + x^2)(1 + y^2)(1 + z^2)}} \le \frac{1}{x^2} + \frac{1}{y^2} + \frac{1}{z^2}.$$

7) Từ BĐT $\cos^2\dfrac{A}{2} + \cos^2\dfrac{B}{2} + \cos^2\dfrac{C}{2} \ge \left(\sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2}\right)^2$, ta có bài toán:  
**Bài toán 7.** *Với $x, y, z$ là các số thực dương thỏa mãn điều kiện $xy + yz + zx = 1$. Chứng minh rằng:*
$$\frac{1}{1 + x^2} + \frac{1}{1 + y^2} + \frac{1}{1 + z^2} \ge \left(\frac{x}{\sqrt{1 + x^2}} + \frac{y}{\sqrt{1 + y^2}} + \frac{z}{\sqrt{1 + z^2}}\right)^2.$$

8) Sử dụng BĐT $\sin\dfrac{A}{2} + \sin\dfrac{B}{2} + \sin\dfrac{C}{2} + \dfrac{1}{\sin\dfrac{A}{2}\sin\dfrac{B}{2}} + \dfrac{1}{\sin\dfrac{B}{2}\sin\dfrac{C}{2}} + \dfrac{1}{\sin\dfrac{C}{2}\sin\dfrac{A}{2}} \ge \dfrac{27}{2}$, ta có bài toán:  
**Bài toán 8.** *Với $x, y, z$ là các số thực dương thỏa mãn điều kiện $xy + yz + zx = 1$. Chứng minh rằng:*
$$\frac{x}{\sqrt{1 + x^2}} + \frac{y}{\sqrt{1 + y^2}} + \frac{z}{\sqrt{1 + z^2}} + \sqrt{\left(1 + \frac{1}{x^2}\right)\left(1 + \frac{1}{y^2}\right)} + \sqrt{\left(1 + \frac{1}{y^2}\right)\left(1 + \frac{1}{z^2}\right)} + \sqrt{\left(1 + \frac{1}{z^2}\right)\left(1 + \frac{1}{x^2}\right)} \ge \frac{27}{2}.$$

9) Sử dụng BĐT $\left(1 + \cos\dfrac{A}{2}\right)\left(1 + \cos\dfrac{B}{2}\right)\left(1 + \cos\dfrac{C}{2}\right) > 4$, ta có bài toán:  
**Bài toán 9.** *Với $x, y, z$ là các số thực dương thỏa mãn điều kiện $xy + yz + zx = 1$. Chứng minh rằng:*
$$\frac{(1 + \sqrt{1 + x^2})(1 + \sqrt{1 + y^2})(1 + \sqrt{1 + z^2})}{\sqrt{(1 + x^2)(1 + y^2)(1 + z^2)}} > 4.$$

Việc khai thác tiếp các bài toán tương tự trên, khai thác kết quả 2, 3 kết hợp các BĐT trong tam giác có thể tạo nhiều bài toán khác cũng như chứng minh các bài toán trên bằng đại số xin dành cho bạn đọc.

---

### Sau đây là một số bài tập luyện tập

**Bài 1.** *Cho $x^2 + y^2 = 1$, chứng minh rằng: $\lvert x + y \rvert \le \sqrt{2}$.* *(Bài tập 20, trang 112, SGK Đại số 10 nâng cao)*  
*HD:* $\lvert x + y \rvert = \lvert \cos t + \sin t \rvert = \left\lvert \sqrt{2}\sin\left(t + \dfrac{\pi}{4}\right) \right\rvert \le \sqrt{2}$.

**Bài 2.** *Tìm GTNN của hàm số $f(x) = \dfrac{1}{x} + \dfrac{2}{1 - x}$ với $0 < x < 1$.* *(Bài 4.20, trang 105, SBT Đại số 10 nâng cao)*  
*HD:* Đặt $\sqrt{x} = \sin\alpha \ \left(\alpha \in \left(0; \dfrac{\pi}{2}\right)\right)$, $F(\alpha) = \dfrac{1}{\sin^2\alpha} + \dfrac{2}{\cos^2\alpha} = 3 + 2\tan^2\alpha + \cot^2\alpha \ge 3 + 2\sqrt{2}$.

**Bài 3.** *Chứng minh rằng với mọi số $a, b$ ta đều có: $-\dfrac{1}{2} \le \dfrac{(a + b)(1 - ab)}{(1 + a^2)(1 + b^2)} \le \dfrac{1}{2}$.*  
*HD:* Đặt $a = \tan\alpha, \ b = \tan\beta$ với $\alpha, \beta \in \left(-\dfrac{\pi}{2}; \dfrac{\pi}{2}\right)$.

**Bài 4.** *Cho $x, y > 0$ và $x + y = 1$. Chứng minh: $\left(x^2 + \dfrac{1}{x^2}\right) + \left(y^2 + \dfrac{1}{y^2}\right) \ge \dfrac{17}{2}$.*  
*HD:* Ta có $x + y = (\sqrt{x})^2 + (\sqrt{y})^2 = 1$, đặt $\sqrt{x} = \cos\alpha, \ \sqrt{y} = \sin\alpha$.

**Bài 5.** *Tìm GTLN và GTNN của hàm số $y = \dfrac{1 + x^4}{(1 + x^2)^2}$.*  
*HD:* Viết lại $y = \dfrac{1 + x^4}{1 + 2x^2 + x^4} = 1 - \dfrac{1}{2}\left(\dfrac{2x}{1 + x^2}\right)^2$. Đặt $x = \tan t \ \left(-\dfrac{\pi}{2} < t < \dfrac{\pi}{2}\right)$, tìm được: $\max y = 1; \ \min y = \dfrac{1}{2}$.

**Bài 6.** *Cho $\begin{cases} x, y, z > 0 \\ x + y + z = 1. \end{cases}$ Chứng minh rằng: $\dfrac{x}{x + yz} + \dfrac{y}{y + zx} + \dfrac{z}{z + xy} \le \dfrac{9}{4}$.*

**Bài 7.** *Cho $\begin{cases} a, b, c > 0 \\ \dfrac{1}{a^2 + 1} + \dfrac{1}{b^2 + 1} + \dfrac{1}{c^2 + 1} = 2. \end{cases}$ Chứng minh rằng: $ab + bc + ca \le \dfrac{3}{2}$.* *(Iran 2005)*  
*HD:* Giả thiết tương đương với $(ab)^2 + (bc)^2 + (ca)^2 + 2(ab)(bc)(ca) = 1$ (tức $x^2 + y^2 + z^2 + 2xyz = 1$ với $x = bc, y = ca, z = ab$? Thực ra $a^2 + b^2 + c^2$ hoặc đặt $\dfrac{1}{a^2+1}=\cos^2 A$, tương đương với $bc = \cos A, ca = \cos B, ab = \cos C$ theo kết quả 3.1). Do đó: $ab + bc + ca \le \dfrac{3}{2} \Leftrightarrow \cos A + \cos B + \cos C \le \dfrac{3}{2}$ (BĐT cơ bản trong tam giác).

**Bài 8.** *Cho các số dương $a, b, c$ thỏa mãn điều kiện: $\dfrac{1}{(a + 1)^2} + \dfrac{1}{(b + 1)^2} + \dfrac{1}{(c + 1)^2} + \dfrac{2}{(a + 1)(b + 1)(c + 1)} = 1$. Chứng minh rằng: $abc \ge 1$.*

**Bài 9.** *Cho $\begin{cases} a, b, c > 0 \\ a + b + c = 1. \end{cases}$ Chứng minh rằng: $\sqrt{3}\left(\dfrac{bc}{a + bc} - \dfrac{\sqrt{abc}}{c + ab}\right) + \dfrac{\sqrt{abc}}{b + ca} \ge \dfrac{2\sqrt{3} - 5}{4}$.*

**Bài 10.** *Cho $a, b, c > 0$ thỏa mãn $ab + bc + ca = 1$. Chứng minh rằng: $\dfrac{a}{1 + a^2} + \dfrac{b}{1 + b^2} + \dfrac{3c}{1 + c^2} \le \sqrt{10}$.*

**Bài 11.** *Cho $x, y, z > 0$ thỏa mãn $x + y + z = 1$. Chứng minh rằng:*
$$\sqrt{\frac{1}{x} - 1}\cdot\sqrt{\frac{1}{y} - 1} + \sqrt{\frac{1}{y} - 1}\cdot\sqrt{\frac{1}{z} - 1} + \sqrt{\frac{1}{z} - 1}\cdot\sqrt{\frac{1}{x} - 1} \ge 6.$$
*(Ukraine 2005)*

**Bài 12.** *Cho $a, b, c > 0$ thỏa mãn $abc + a + b = c$. Tìm GTLN của $Q = \dfrac{a}{a^2 + 1} + \dfrac{b}{b^2 + 1} + \dfrac{c}{c^2 + 1}$.*

**Bài 13.** *Cho $a, b, c > 0$. Chứng minh rằng: $(a^2 + 2)(b^2 + 2)(c^2 + 2) \ge 9(ab + bc + ca)$.* *(APMO 2004)*

**Bài 14.** *Cho $a, b, c \ge 0$ thỏa mãn $a^2 + b^2 + c^2 + abc = 4$. Chứng minh rằng: $0 \le ab + bc + ca - abc \le 2$.* *(USA 2001)*

**Bài 15.** *Cho $a, b, c, d > 0$ thỏa mãn $2(ab + ac + ad + bc + bd + cd) + abc + bcd + cda + dab = 16$. Chứng minh rằng:*
$$3(a + b + c + d) > 2(ab + ac + ad + bc + bd + cd).$$
*(Việt Nam 1996)*
