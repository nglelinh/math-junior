---
layout: thtt_article
title: "Bình luận về Đề thi tuyển sinh Đại học khối A, năm 2011"
slug: "04-binh-luan-ve-de-thi-tuyen-sinh-dai-hoc-khoi-a-nam-2011"
section: "Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học"
author: "Thanh Loan (Hải Dương), Nguyễn Phúc (Nghệ An), Nguyễn Anh Dũng (Hà Nội)"
issue: 409
month: "07"
year: 2011
magazine_pages: "5–7"
pages: "5–7"
lang: vi
permalink: /thtt/409/04-binh-luan-ve-de-thi-tuyen-sinh-dai-hoc-khoi-a-nam-2011/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/409/photos/header-chuan-bi-dh.webp' | relative_url }}" alt="Chuẩn bị cho kì thi tốt nghiệp THPT và thi vào Đại học">
</figure>

*LTS. Đề thi tuyển sinh vào Đại học Khối A năm nay sát với chương trình và Cấu trúc đề thi tuyển sinh của Bộ Giáo dục và Đào tạo đã ban hành. Một số câu trong đề có một số ý mang tính phân loại học sinh, đặc biệt là Câu V. Dưới đây là phần hướng dẫn và nhận xét một số câu tương đối khó trong đề thi của các Thầy cô giáo: Thanh Loan (Hải Dương), Nguyễn Phúc (Nghệ An), Nguyễn Anh Dũng (Hà Nội).*

### CÂU I
*Cho hàm số $y = \dfrac{-x + 1}{2x - 1}$ $(C)$. Chứng minh rằng với mọi $m$ đường thẳng $y = x + m$ luôn cắt đồ thị $(C)$ của hàm số đã cho tại hai điểm phân biệt $A$ và $B$. Gọi $k_1, k_2$ lần lượt là hệ số góc của các tiếp tuyến với $(C)$ tại $A$ và $B$. Tìm $m$ để tổng $k_1 + k_2$ đạt giá trị lớn nhất.*

**Hướng dẫn.** PT hoành độ giao điểm của $(C)$ với đường thẳng $d: y = x + m$ là

$$\frac{-x + 1}{2x - 1} = x + m \Leftrightarrow \begin{cases} f(x) = 2x^2 + 2mx - m - 1 = 0 \quad (1) \\ x \ne \dfrac{1}{2}. \end{cases}$$

PT $(1)$ có $\Delta' = (m + 1)^2 + 1 > 0, \forall m \in \mathbb{R}$ và $f\left(\dfrac{1}{2}\right) = -\dfrac{1}{2} \ne 0$ nên PT $(1)$ luôn có hai nghiệm phân biệt khác $\dfrac{1}{2}$. Do đó $d$ luôn cắt $(C)$ tại hai điểm phân biệt $A, B$ có hoành độ thứ tự là $x_1, x_2$ và $x_1 + x_2 = -m$; $x_1x_2 = -\dfrac{m + 1}{2}$ (theo định lí Viète).

$$\Rightarrow x_1^2 + x_2^2 = m^2 + m + 1.$$

Ta có

$$k_1 + k_2 = -\frac{1}{(2x_1 - 1)^2} - \frac{1}{(2x_2 - 1)^2} = -\frac{4(x_1^2 + x_2^2) - 4(x_1 + x_2) + 2}{(4x_1x_2 - 2(x_1 + x_2) + 1)^2} = -4(m + 1)^2 - 2.$$

Vậy $k_1 + k_2$ đạt giá trị lớn nhất bằng $-2$ tại $m = -1$.

**Nhận xét.** Đây là bài tập cơ bản ứng dụng định lí Viète của PT bậc hai và hệ số góc tại $x_0$ là $k = f'(x_0)$.

**Bài luyện tập.** *Cho hàm số $y = \dfrac{(1 + 2m)x - 2}{x - 1}$. Tìm $m$ để đường thẳng $y = x + 1$ cắt đồ thị hàm số tại hai điểm $A, B$ sao cho $AB = \sqrt{2}$.*

### CÂU II.1
*Giải phương trình*

$$\frac{1 + \sin 2x + \cos 2x}{1 + \cot^2 x} = \sqrt{2}\sin x \sin 2x.$$

**Hướng dẫn.** ĐK. $\sin x \ne 0$. Biến đổi PT về dạng

$$\sin^2 x(2\cos^2 x + 2\sin x \cos x) = 2\sqrt{2}\sin^2 x \cos x \Leftrightarrow 2\sin^2 x \cos x(\cos x + \sin x - \sqrt{2}) = 0.$$

Do ĐK $\sin x \ne 0$ nên

$$\left[\begin{aligned} &\cos x = 0 \\ &\cos x + \sin x = \sqrt{2} \end{aligned}\right. \Leftrightarrow \left[\begin{aligned} &x = \frac{\pi}{2} + k\pi \; (k \in \mathbb{Z}) \\ &x = \frac{\pi}{4} + 2m\pi \; (m \in \mathbb{Z}). \end{aligned}\right.$$

**Nhận xét.** Thí sinh dễ quên đặt điều kiện $\sin x \ne 0$ nên không loại nghiệm $\sin x = 0$.

**Bài luyện tập.** *Giải phương trình $\dfrac{1 + \sin 2x - \cos 2x}{1 + \tan^2 x} = \cos x \sin 2x$.*

### CÂU II.2
*Giải hệ phương trình*

$$\begin{cases} 5x^2y - 4xy^2 + 3y^3 - 2(x + y) = 0 & (1) \\ xy(x^2 + y^2) + 2 = (x + y)^2 & (2) \end{cases} \quad (x, y \in \mathbb{R}).$$

**Hướng dẫn.** Đặt $u = x + y$, $v = xy$ thì PT $(2)$ có dạng

$$v(u^2 - 2v) + 2 = u^2 \Leftrightarrow (v - 1)(u^2 - 2v - 2) = 0 \Leftrightarrow v = 1 \text{ hoặc } u^2 = 2v + 2.$$

- Với $v = 1$ thì $xy = 1 \Leftrightarrow y = \dfrac{1}{x}$, thay vào PT $(1)$ ta có

$$3y^4 - 6y^2 + 3 = 0 \Leftrightarrow (y^2 - 1)^2 = 0 \Leftrightarrow y = \pm 1.$$

Tìm được $(x; y) = (1; 1), (-1; -1)$ $(*)$.

- Với $u^2 = 2v + 2$ thì $x^2 + y^2 = 2$, thay vào PT $(1)$ và biến đổi được

$$(x - 2y)(xy - 1) = 0 \Leftrightarrow \left[\begin{aligned} &x = 2y \\ &xy = 1 \text{ (đã xét ở trên).} \end{aligned}\right.$$

Từ hệ $\begin{cases} x = 2y \\ x^2 + y^2 = 2 \end{cases}$ ta tìm thêm được

$$(x; y) = \left(\frac{2\sqrt{10}}{5}; \frac{\sqrt{10}}{5}\right); \quad \left(\frac{-2\sqrt{10}}{5}; \frac{-\sqrt{10}}{5}\right). \quad (**)$$

Vậy HPT có bốn nghiệm ở $(*)$ và $(**)$.

**Nhận xét.** Đây là bài toán tương đối khó. PT $(2)$ đối xứng với $x$ và $y$ nên việc đặt biến phụ giúp ta dễ nhìn ra mối liên hệ giữa $x$ và $y$.

**Bài luyện tập.** *Giải hệ phương trình*

$$\begin{cases} -x^2y + 2xy^2 + 3y^3 - 4(x + y) = 0 \\ xy(x^2 + y^2) - 1 = 3xy - (x + y)^2. \end{cases}$$

### CÂU III
*Tính tích phân*

$$I = \int_0^{\frac{\pi}{4}} \frac{x\sin x + (x + 1)\cos x}{x\sin x + \cos x}\,\mathrm{d}x.$$

**Hướng dẫn.** Biến đổi biểu thức dưới dấu tích phân thành

$$1 + \frac{x\cos x}{x\sin x + \cos x} = 1 + \frac{(x\sin x + \cos x)'}{x\sin x + \cos x}.$$

$$I = \left(x + \ln|x\sin x + \cos x|\right)\Big|_0^{\frac{\pi}{4}} = \frac{\pi}{4} + \ln\frac{\pi + 4\sqrt{2}}{8}.$$

**Nhận xét.** Ngoài cách trên có thể đặt $t = x\sin x + \cos x$ thì $\mathrm{d}t = x\cos x\,\mathrm{d}x$ và dùng phương pháp đổi biến số.

**Bài luyện tập.** *Tính tích phân $J = \displaystyle\int_0^{\frac{\pi}{4}} \frac{2x\cos x + (x - 2)\sin x}{x\cos x - \sin x}\,\mathrm{d}x$.*

### CÂU IV
*Cho hình chóp $S.ABC$ có đáy $ABC$ là tam giác vuông cân tại $B$, $AB = BC = 2a$; hai mặt phẳng $(SAB)$ và $(SAC)$ cùng vuông góc với mặt phẳng $(ABC)$. Gọi $M$ là trung điểm của $AB$; mặt phẳng qua $SM$ và song song với $BC$, cắt $AC$ tại $N$. Biết góc giữa hai mặt phẳng $(SBC)$ và $(ABC)$ bằng $60^\circ$. Tính thể tích khối chóp $S.BCNM$ và khoảng cách giữa hai đường thẳng $AB$ và $SN$ theo $a$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/409/figures/04-cau-iv.svg' | relative_url }}" alt="Hình vẽ Câu IV — Hình chóp S.ABC">
  <figcaption>Hình vẽ Câu IV</figcaption>
</figure>

**Hướng dẫn.**
- Từ giả thiết có $SA \perp \mathrm{mp}(ABC)$ và $\widehat{SBA} = 60^\circ$. Do đó $SA = AB\sqrt{3} = 2a\sqrt{3}$. Suy ra $V_{S.ABC} = \dfrac{1}{3}SA \cdot S_{ABC} = \dfrac{4a^3\sqrt{3}}{3}$. Ta thấy $V_{S.BCNM} = \dfrac{3}{4}V_{S.ABC} = a^3\sqrt{3}$.
- Trong $(ABC)$ dựng hình vuông $AMNQ$. Trong $(ASQ)$ kẻ $AH \perp SQ$, thì do $NQ \perp SA$, $NQ \perp AQ$ nên $NQ \perp (SAQ) \Rightarrow NQ \perp AH$. Từ đó $AH \perp (SQN)$, nghĩa là $AH = d(AB, SN)$. Sử dụng hệ thức lượng cho tam giác vuông $SAQ$ với đường cao $AH$, ta có

$$\frac{1}{AH^2} = \frac{1}{SA^2} + \frac{1}{AQ^2} = \frac{1}{12a^2} + \frac{1}{a^2} \Rightarrow AH = \frac{2a\sqrt{39}}{13}.$$

Do đó $d(AB, SN) = \dfrac{2a\sqrt{39}}{13}$.

**Nhận xét.** 1) Ở ý thứ nhất của câu IV đòi hỏi thí sinh xác định được $SA$ là đường cao của hình chóp $S.ABC$ từ giả thiết cả hai mặt phẳng $(SAB)$ và $(SAC)$ cùng vuông góc với mặt phẳng $(ABC)$. Đồng thời để tính được độ dài đường cao $SA$, từ đó suy ra $V_{S.BCNM}$ thì phải chỉ ra được $\widehat{SBA}$ là một góc phẳng nhị diện tạo bởi hai mặt phẳng $(SBC)$ và $(ABC)$.

2) Ở ý thứ hai, có thể tính gián tiếp khoảng cách giữa $AB$ và $SN$ theo công thức: $V_{SABN} = \dfrac{1}{6}AB \cdot SN \cdot d(AB, SN) \cdot \sin\alpha$ (trong đó $\alpha$ là góc giữa $AB$ và $SN$, hay là góc nhọn tạo bởi $SN$ và $PN$, với $P$ là trung điểm của đoạn thẳng $BC$).

**Bài luyện tập.** *Cho hình chóp $S.ABC$ có đáy $ABC$ là tam giác vuông tại $C$, $CA = a$, $CB = b$. Cạnh bên $SA$ vuông góc với mặt phẳng đáy. Số đo góc phẳng nhị diện cạnh $BC$ của hình chóp $S.ABC$ bằng $\alpha$. $D$ là trung điểm của đoạn thẳng $AB$.*
*a) Tính thể tích hình chóp $S.ABC$.*
*b) Tính khoảng cách giữa hai đường thẳng $AC$ và $SD$.*
*c) Tính khoảng cách giữa hai đường thẳng $BC$ và $SD$.*

### CÂU V
*Cho $x, y, z$ là ba số thực thuộc đoạn $[1; 4]$ và $x \ge y$, $x \ge z$. Tìm giá trị nhỏ nhất của biểu thức*

$$P = \frac{x}{2x + 3y} + \frac{y}{y + z} + \frac{z}{z + x}.$$

**Hướng dẫn.** *(Sử dụng sự biến thiên của hàm số).* Ta có

$$P = \frac{1}{2 + 3\cdot\dfrac{y}{x}} + \frac{1}{1 + \dfrac{z}{y}} + \frac{1}{1 + \dfrac{x}{z}}.$$

Đặt $a = \dfrac{y}{x}$; $b = \dfrac{z}{y}$; $c = \dfrac{x}{z}$ thì $abc = 1$; $\dfrac{1}{4} \le a \le 1$; $1 \le c \le 4$. Ta được

$$P = \frac{1}{2 + 3a} + \frac{1}{1 + b} + \frac{1}{1 + c} = \frac{bc}{2bc + 3} + \frac{1}{1 + b} + \frac{1}{1 + c}. \tag{1}$$

Ta có $\dfrac{1}{1 + b} + \dfrac{1}{1 + c} \ge \dfrac{2}{1 + \sqrt{bc}}$ với $bc = \dfrac{x}{y} \ge 1$ $(2)$ (BĐT $(2) \Leftrightarrow (\sqrt{bc} - 1)(\sqrt{b} - \sqrt{c})^2 \ge 0$; đẳng thức xảy ra khi $bc = 1$ hoặc $b = c$).

Do đó $P \ge \dfrac{bc}{2bc + 3} + \dfrac{2}{1 + \sqrt{bc}}$. Lại đặt $t = \sqrt{bc}$; vì $1 \le bc = \dfrac{x}{y} \le 4$ nên $1 \le t \le 2$. Ta được

$$P \ge \frac{t^2}{2t^2 + 3} + \frac{2}{1 + t} = f(t).$$

Ta có $f'(t) = \dfrac{-8t^4 + 6t^2(t - 2) + 6(t - 3)}{(2t^2 + 3)^2(1 + t)^2} < 0$ với $1 \le t \le 2$, nên hàm số $f(t)$ nghịch biến trong $[1; 2]$. Do đó $P \ge f(t) \ge f(2) = \dfrac{34}{33}$.

Vậy $\min P = \dfrac{34}{33}$ khi $t = \sqrt{bc} = 2$ và $b = c$; tương ứng với $x = 4; y = 1; z = 2$.

**Nhận xét.** 1) Đây là bài khó dành cho học sinh giỏi. Nếu hai số dương $b, c$ thỏa mãn $bc < 1$ thì ta có $\dfrac{1}{1 + b} + \dfrac{1}{1 + c} \le \dfrac{2}{1 + \sqrt{bc}}$, đẳng thức xảy ra khi $bc = 1$ hoặc $b = c$.

2) Ngoài cách trên, ta có thể coi $P = g(z)$ là một hàm số của biến số $z$ còn $x, y$ là tham số thì

$$g'(z) = -\frac{y}{(y + z)^2} + \frac{x}{(z + x)^2} = \frac{(x - y)(z^2 - xy)}{(y + z)^2(z + x)^2},$$

$g'(z) = 0 \Leftrightarrow x = y$ hoặc $z^2 = xy$.

- Nếu $x = y$ thì $P = \dfrac{6}{5}$.
- Nếu $x > y$ thì $g'(z) = 0$ tại $z = \sqrt{xy}$ và $g'(z)$ đổi dấu từ $-$ sang $+$ qua $z = \sqrt{xy}$. Vì vậy

$$P = g(z) \ge g(\sqrt{xy}) = \frac{x}{2x + 3y} + \frac{2\sqrt{y}}{\sqrt{y} + \sqrt{x}} = \frac{\dfrac{x}{y}}{2\dfrac{x}{y} + 3} + \frac{2}{1 + \sqrt{\dfrac{x}{y}}}.$$

Đặt $t = \sqrt{\dfrac{x}{y}}$; do $1 < \dfrac{x}{y} \le 4$, nên $1 \le t \le 2$. Ta được $P \ge \dfrac{t^2}{2t^2 + 3} + \dfrac{2}{1 + t} = f(t)$; trở về lời giải ban đầu.

**Bài luyện tập.** *Cho $x, y, z$ là ba số thực thuộc đoạn $[1; 9]$ và $x \ge y$, $x \ge z$. Tìm giá trị lớn nhất và nhỏ nhất của biểu thức $P = \dfrac{x}{x + 2y} + \dfrac{y}{y + z} + \dfrac{z}{z + x}$.*

### CÂU VIb.1
*Trong mặt phẳng tọa độ $Oxy$, cho elip $(E): \dfrac{x^2}{4} + \dfrac{y^2}{1} = 1$. Tìm tọa độ các điểm $A$ và $B$ thuộc $(E)$, có hoành độ dương sao cho tam giác $OAB$ cân tại $O$ và có diện tích lớn nhất.*

**Hướng dẫn.** Giả sử $A(x_A; y_A)$; $B(x_B; y_B)$. Từ giả thiết có $x_A = x_B > 0$ và $y_B = -y_A$. Do đó

$$S_{OAB} = \frac{1}{2}AB \cdot d(O; AB) = |x_A \cdot y_A|.$$

Áp dụng BĐT Cauchy cho hai số dương và lưu ý rằng $A \in (E)$, ta thấy

$$|x_A \cdot y_A| = 2\sqrt{\frac{x_A^2}{4} \cdot y_A^2} \le \frac{x_A^2}{4} + \frac{y_A^2}{1} = 1.$$

Nghĩa là $S_{OAB} \le 1$. Từ đó suy ra $S_{OAB}$ lớn nhất khi và chỉ khi

$$A\left(\sqrt{2}; \frac{1}{\sqrt{2}}\right); \; B\left(\sqrt{2}; -\frac{1}{\sqrt{2}}\right) \quad \text{hoặc} \quad A\left(\sqrt{2}; -\frac{1}{\sqrt{2}}\right); \; B\left(\sqrt{2}; \frac{1}{\sqrt{2}}\right).$$

**Bài luyện tập.** *Trong mặt phẳng tọa độ $Oxy$ cho elip $(E): \dfrac{x^2}{8} + \dfrac{y^2}{4} = 1$ và đường thẳng $d: x - y\sqrt{2} + 2 = 0$.*
*a) Chứng minh rằng $d$ luôn cắt $(E)$ tại hai điểm phân biệt $A$ và $B$. Tính độ dài đoạn thẳng $AB$.*
*b) Tìm tọa độ điểm $C$ trên $(E)$ sao cho tam giác $ABC$ có diện tích lớn nhất.*
