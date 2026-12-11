---
layout: thtt_article
title: "Ứng dụng định lí Vi-ét để xét nghiệm của một số phương trình bậc ba, bậc bốn"
slug: "06-ung-dung-dinh-li-vi-et-de-xet-nghiem-cua-mot-so-phuong-trinh-bac-ba-bac-bon"
section: "Phương pháp giải toán"
author: "Lê Ngọc Thúy (GV trường CĐSP Nghệ An)"
issue: 335
month: "05"
year: 2005
magazine_pages: "8–10, 26"
pages: "8–10, 26"
lang: vi
permalink: /thtt/335/06-ung-dung-dinh-li-vi-et-de-xet-nghiem-cua-mot-so-phuong-trinh-bac-ba-bac-bon/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/335/photos/banner-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

Trong chương trình toán THCS để giải phương trình (PT) bậc ba, bậc bốn người ta thường tìm cách giảm bậc PT dựa trên các phương pháp: tìm nghiệm nguyên, phân tích thành nhân tử, đặt ẩn phụ, ... (xem Toán học và Tuổi trẻ các số 304 tháng 10.2002, số 305 tháng 11.2002, số 315 tháng 9.2003). Mỗi phương pháp giải được một số dạng PT bậc ba, bậc bốn. Trong bài báo này xin giới thiệu một phương pháp nữa, dựa vào mối liên hệ đặc biệt giữa các nghiệm, từ đó xác định được hệ thức liên hệ giữa các hệ số của PT bậc ba, bậc bốn, rồi suy ra cách giải một số dạng nữa của PT bậc ba, bậc bốn. Để làm điều đó ta cần sử dụng định lí Vi-ét về mối liên hệ giữa các nghiệm với các hệ số của PT. Ta chỉ hạn chế xét PT có hệ số bậc cao nhất bằng $1$ vì nếu khác đi thì chỉ việc chia mọi hệ số cho hệ số bậc cao nhất đó.

### Định lí Vi-ét đối với phương trình bậc ba

Giả sử phương trình bậc ba
$$x^3 + ax^2 + bx + c = 0 \tag{1}$$
có ba nghiệm $x_1, x_2, x_3$ thì có các hệ thức:
$$\begin{cases} x_1 + x_2 + x_3 = -a & (2) \\ x_1x_2 + x_1x_3 + x_2x_3 = b & (3) \\ x_1x_2x_3 = -c & (4) \end{cases}$$

**Chứng minh.** Vì $x_1, x_2, x_3$ là các nghiệm của PT bậc ba (1) nên
$$x^3 + ax^2 + bx + c = (x - x_1)(x - x_2)(x - x_3).$$
Khai triển vế phải của đẳng thức này với chú ý rằng đẳng thức đúng với mọi giá trị của biến ta suy ra các hệ thức (2), (3), (4).

#### Bài toán 1
*Tìm hệ thức giữa các hệ số của phương trình $x^3 + ax^2 + bx + c = 0$, biết rằng PT này có ba nghiệm mà một nghiệm bằng tổng hai nghiệm còn lại.*

**Lời giải.** Giả sử $x_1 + x_2 = x_3$. Thay thế vào (2) được $x_1 + x_2 = x_3 = -a/2 \quad (5)$. Từ (5) và (3) có $x_1x_2 = b - (a^2/4) \quad (6)$. Từ (5), (6) và (4) suy ra hệ thức:
$$a^3 - 4ab + 8c = 0. \tag{7}$$

Vấn đề đảo lại là: nếu một PT bậc ba (1) thỏa mãn hệ thức (7) mà có ba nghiệm thì có xảy ra hệ thức (5) không?

#### Bài toán 2
*Nếu phương trình $x^3 + ax^2 + bx + c = 0 \quad (1)$ có các hệ số thỏa mãn hệ thức $a^3 - 4ab + 8c = 0 \quad (7)$ thì nó có ít nhất một nghiệm là $x = -a/2$.*

**Chứng minh.** Từ (7) có $c = \dfrac{a}{2}\left(b - \dfrac{a^2}{4}\right)$. Biến đổi:
$$x^3 + ax^2 + bx + c = x^2\left(x + \frac{a}{2}\right) + \frac{a}{2}x\left(x + \frac{a}{2}\right) + \left(b - \frac{a^2}{4}\right)x + \frac{a}{2}\left(b - \frac{a^2}{4}\right)$$
$$= \left(x + \frac{a}{2}\right)\left(x^2 + \frac{a}{2}x + b - \frac{a^2}{4}\right).$$
Như vậy nếu PT (1) thỏa mãn (7) thì có một nghiệm là $x_1 = -a/2$ và:
- nếu $\Delta_1 = 5a^2 - 16b < 0$ thì PT (1) chỉ có 1 nghiệm thực kể trên,
- nếu $\Delta_1 = 5a^2 - 16b > 0$ thì có thêm 2 nghiệm nữa,
- nếu $\Delta_1 = 5a^2 - 16b = 0$ thì có thêm 1 nghiệm kép.

Trong cả hai trường hợp sau kể trên thì $x_2 + x_3 = x_1 = -a/2$ thỏa mãn (5).

**Ví dụ 1.** Giải phương trình $36x^3 - 12x^2 - 5x + 1 = 0$.

**Lời giải.** Chuyển PT trên về dạng
$$x^3 - \frac{1}{3}x^2 - \frac{5}{36}x + \frac{1}{36} = 0.$$
Hệ thức (7) $a^3 - 4ab + 8c = 0$ thỏa mãn nên phương trình có ít nhất một nghiệm là $x_1 = -a/2 = 1/6$. Biến đổi vế trái PT trên như khi chứng minh bài toán 2 được:
$$x^3 - \frac{1}{3}x^2 - \frac{5}{36}x + \frac{1}{36} = \left(x - \frac{1}{6}\right)\left(x^2 - \frac{1}{6}x - \frac{1}{6}\right).$$
Giải tiếp PT bậc hai, ta tìm được 2 nghiệm nữa là $x_2 = \dfrac{1}{2}$, $x_3 = \dfrac{-1}{3}$.

**Ví dụ 2.** Giải phương trình $x^3 + 2x^2 + 4x + 3 = 0$.

**Lời giải.** Hệ thức (7) thỏa mãn nên PT có ít nhất một nghiệm là $x_1 = -a/2 = -1$. Biến đổi vế trái PT trên thành:
$$x^3 + 2x^2 + 4x + 3 = (x + 1)(x^2 + x + 3).$$
Vì $x^2 + x + 3 > 0$ với mọi $x$ nên PT ban đầu chỉ có 1 nghiệm thực $x = -1$.

### Định lí Vi-ét đối với phương trình bậc bốn

Giả sử phương trình bậc bốn
$$x^4 + ax^3 + bx^2 + cx + d = 0 \tag{8}$$
có bốn nghiệm $x_1, x_2, x_3, x_4$ thì có các hệ thức:
$$\begin{cases} x_1 + x_2 + x_3 + x_4 = -a & (9) \\ x_1x_2 + x_1x_3 + x_1x_4 + x_2x_3 + x_2x_4 + x_3x_4 = b & (10) \\ x_1x_2x_3 + x_1x_2x_4 + x_1x_3x_4 + x_2x_3x_4 = -c & (11) \\ x_1x_2x_3x_4 = d & (12) \end{cases}$$

**Chứng minh.** Vì $x_1, x_2, x_3, x_4$ là nghiệm của PT bậc bốn (8) nên
$$x^4 + ax^3 + bx^2 + cx + d = (x - x_1)(x - x_2)(x - x_3)(x - x_4).$$
Khai triển vế phải của đẳng thức này với chú ý rằng đẳng thức đúng với mọi giá trị của biến $x$ ta suy ra các hệ thức (9), (10), (11), (12).

#### Bài toán 3
*Tìm hệ thức giữa các hệ số của phương trình $x^4 + ax^3 + bx^2 + cx + d = 0 \quad (8)$, biết rằng phương trình này có bốn nghiệm và tổng hai nghiệm bằng tổng hai nghiệm còn lại.*

**Lời giải.** Giả sử $x_1 + x_2 = x_3 + x_4$. Từ đó và (9) suy ra:
$$x_1 + x_2 = x_3 + x_4 = -a/2. \tag{13}$$
Từ (10) có $x_1x_2 + x_3x_4 + (x_1 + x_2)(x_3 + x_4) = b$. Thay (13) vào đẳng thức này được:
$$x_1x_2 + x_3x_4 = b - (a^2/4). \tag{14}$$
Từ (13) và (11) có $x_1x_2 + x_3x_4 = 2c/a \quad (15)$.
Từ (14) và (15) suy ra hệ thức:
$$a^3 - 4ab + 8c = 0. \tag{16}$$
Các bạn hãy so sánh hệ thức (7) của PT bậc ba và hệ thức (16) của PT bậc bốn!

Vấn đề đảo lại là: nếu một PT bậc bốn (8) thỏa mãn hệ thức (16) mà có bốn nghiệm thì có xảy ra hệ thức (13) không?

#### Bài toán 4
*Nếu phương trình $x^4 + ax^3 + bx^2 + cx + d = 0 \quad (8)$ có các hệ số thỏa mãn hệ thức $a^3 - 4ab + 8c = 0 \quad (16)$ thì khi đặt ẩn phụ $t = x + (a/4)$ ta sẽ chuyển được việc giải PT (8) về giải PT trùng phương đối với ẩn $t$.*

**Chứng minh.** Thay $x = t - (a/4)$ vào vế trái của PT (8) rồi khai triển và rút gọn ta được PT:
$$t^4 + \left(b - \frac{3a^2}{8}\right)t^2 + \left(\frac{a^3}{8} - \frac{ab}{2} + c\right)t + \frac{a}{4}\left(\frac{ab}{4} - c - \frac{3a^3}{64}\right) + d = 0.$$
Thay (16) vào PT này được PT trùng phương:
$$t^4 + \left(b - \frac{3a^2}{8}\right)t^2 + \frac{a^2}{8}\left(\frac{5a^2}{16} - b\right) + d = 0. \tag{17}$$
Tính biệt số $\Delta_2 = b^2 - \dfrac{a^2 b}{4} - \dfrac{a^4}{64} - 4d$:
- Nếu $\Delta_2 < 0$ thì PT (17) vô nghiệm suy ra PT (8) vô nghiệm.
- Nếu $\Delta_2 = 0$ thì PT (17) có nghiệm kép $t^2 = \dfrac{3a^2}{16} - \dfrac{b}{2}$.
- Nếu $\Delta_2 > 0$ thì PT (17) có hai nghiệm (theo $t^2$). Từ đó suy ra nghiệm của PT (8).

**Ví dụ 3.** Giải phương trình $x^4 - 4x^3 + 5x^2 - 2x - 6 = 0$.

**Lời giải.** Hệ thức (16) thỏa mãn nên ta đặt $t = x + (a/4) = x - 1$. Thay $x = t + 1$ vào PT trên được PT trùng phương $t^4 - t^2 - 6 = 0$.
Giải PT này được $t^2 = 3$, còn $t^2 = -2$ bị loại. Từ đó tìm được hai nghiệm của PT ban đầu là $x_1 = 1 - \sqrt{3}$ và $x_2 = 1 + \sqrt{3}$.

#### Bài toán 5
*Tìm hệ thức giữa các hệ số của phương trình $x^4 + ax^3 + bx^2 + cx + d = 0 \quad (8)$, biết rằng PT (8) có bốn nghiệm mà tích hai nghiệm bằng tích hai nghiệm còn lại.*

**Lời giải.** Giả sử đặt $y = x_1x_2 = x_3x_4$. Từ (12) có $y^2 = d$ hay $(x_1x_2)^2 = (x_3x_4)^2 = d \quad (18)$.
Theo (11) và (9) có:
$$c^2 = [y(x_1 + x_2) + y(x_3 + x_4)]^2 = y^2(x_1 + x_2 + x_3 + x_4)^2 = y^2 a^2 = da^2.$$
Ta có hệ thức:
$$c^2 = a^2 \cdot d. \tag{19}$$

Vấn đề đảo lại là: nếu một PT bậc bốn thỏa mãn hệ thức (19) thì có xảy ra hệ thức (18) không?

#### Bài toán 6
*Nếu phương trình $x^4 + ax^3 + bx^2 + cx + d = 0 \quad (8)$ có các hệ số thỏa mãn hệ thức $c^2 = a^2 \cdot d \quad (19)$ và*
a) *nếu $d = 0$ thì PT (8) có nghiệm $x_1 = 0$, ta chuyển được việc giải PT (8) về giải PT bậc hai $x^2 + ax + b = 0$;*
b) *nếu $d \ne 0$ thì đặt ẩn phụ $t = x + \dfrac{c}{ax}$, ta chuyển được việc giải PT (8) về PT bậc hai đối với $t$.*

**Lời giải.**
a) Giải dễ dàng (vì $d = 0 \Rightarrow c = 0$, PT trở thành $x^2(x^2 + ax + b) = 0$).
b) Từ $d \ne 0$ thì nghiệm (nếu có) $x \ne 0$. Chia hai vế của PT (8) cho $x^2$ và sử dụng (19) được:
$$x^2 + ax + b + \frac{c}{x} + \frac{d}{x^2} = x^2 + \frac{c^2}{a^2x^2} + \frac{2cx}{ax} + a\left(x + \frac{c}{ax}\right) + b - \frac{2c}{a} = \left(x + \frac{c}{ax}\right)^2 + a\left(x + \frac{c}{ax}\right) + b - \frac{2c}{a}.$$
Từ đó đặt ẩn phụ $t = x + \dfrac{c}{ax}$ ta chuyển về giải PT:
$$t^2 + at + b - \frac{2c}{a} = 0.$$
Giải PT bậc hai này rồi suy ra nghiệm $x$ của PT (8).

**Ví dụ 4.** Giải phương trình $x^4 - x^3 - 10x^2 - 2x + 4 = 0$.

**Lời giải.** Hệ thức (19) thỏa mãn. Đặt $t = x + \dfrac{c}{ax}$ hay $t = x + \dfrac{2}{x}$ (trên bản in gốc ghi $t = x - \frac{2}{x}$, chú ý $c/a = (-2)/(-1) = 2$ nên đặt $t = x + \frac{2}{x}$ dẫn đến $t^2 - t - 14 = 0$, còn với PT $x^4 - x^3 - 10x^2 + 2x + 4 = 0$ đặt $t = x - \frac{2}{x}$ dẫn đến $t^2 - t - 6 = 0$). Theo bản in gốc, biến đổi như lời giải bài toán 6 dẫn đến PT bậc hai $t^2 + t - 6 = 0$, có nghiệm $t_1 = 2, t_2 = -3$, từ đó suy ra nghiệm:
$$x_1 = 1 + \sqrt{3}, \quad x_2 = 1 - \sqrt{3}, \quad x_3 = \frac{-3 + \sqrt{17}}{2}, \quad x_4 = \frac{-3 - \sqrt{17}}{2}.$$

Tương tự như thế các bạn bắt buộc các nghiệm của PT bậc ba hay PT bậc bốn có mối liên hệ nào đó khác thì sẽ tìm ra các hệ thức liên hệ giữa các nghiệm của PT bậc ba hay PT bậc bốn, từ đó suy ra cách giải các PT dạng đặc biệt này.

### Bài tập *(tiếp trang 26)*

Để luyện tập áp dụng các phương pháp giải toán nêu trên, mời các bạn giải các bài tập sau:

**Bài 1.** Giải các phương trình:
a) $x^4 + 2x^3 + 2x^2 + 10x + 25 = 0$
b) $x^4 + 2x^3 + 3x^2 + 2x - 3 = 0$.

**Bài 2.** Tìm hệ thức giữa các hệ số của phương trình $x^3 + ax^2 + bx + c = 0$ biết rằng phương trình này có ba nghiệm mà bình phương một nghiệm bằng tổng các bình phương của hai nghiệm còn lại.

*Đáp số:* $a^4(a^2 - 2b) = 2(a^3 - 2ab + c)^2$.
