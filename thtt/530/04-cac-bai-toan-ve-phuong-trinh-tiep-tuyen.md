---
layout: thtt_article
title: "Các bài toán về phương trình tiếp tuyến"
slug: "04-cac-bai-toan-ve-phuong-trinh-tiep-tuyen"
section: "Diễn đàn dạy học Toán"
author: "Lê Phúc Lữ (ĐHKHTN, ĐHQG TP. Hồ Chí Minh), Trần Quốc Tú (THPT Gia Định, TP. Hồ Chí Minh), Trần Bá Đạt (Wayne State University, USA)"
issue: 530
month: 8
year: 2021
magazine_pages: "17–21, 24"
pages: "17–21, 24"
lang: vi
permalink: /thtt/530/04-cac-bai-toan-ve-phuong-trinh-tiep-tuyen/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/530/photos/sec-dien-dan.webp' | relative_url }}" alt="Biểu trưng mục Diễn đàn dạy học Toán">
</figure>

Tạp chí TH&TT đã nhiều lần có các bài viết đề cập đến chủ đề "phương trình tiếp tuyến" như: số 363 tháng 09/2007, số 420 tháng 06/2012, số 460 tháng 10/2015, ... Trong bài viết này, các tác giả không đề cập lại các dạng cơ bản, phổ biến mà giới thiệu các bài toán mới lạ có liên quan, đặc biệt trong các đề thi THPT Quốc gia. Ngoài ra, ta sẽ không dùng điều kiện tiếp xúc giữa hai đồ thị mà chỉ giới hạn ở công thức phương trình tiếp tuyến quen thuộc.

## I. Kiến thức cần nhớ

**Định lý 1.** *Cho điểm $M$ có hoành độ $x_0$ trên đồ thị $(C)$ của đường cong $y = f(x)$. Khi đó, hệ số góc của đường tiếp tuyến $(d)$ của $(C)$ tại $M$ là $k = f'(x_0)$, và vì thế*
$$(d): y = f'(x_0)(x - x_0) + f(x_0).$$

**Định lý 2.** *Cho đa thức $f(x)$ có bậc lớn hơn $1$ với đồ thị $(C)$ và đường thẳng $(d)$ tiếp xúc $(C)$ tại điểm có hoành độ $x_0$. Khi đó phương trình hoành độ giao điểm giữa $(C), (d)$ sẽ có nghiệm kép (hoặc nghiệm bội ba trở lên) là $x = x_0$.*

**Chứng minh.** Từ PT tiếp tuyến $(d)$, ta có PT hoành độ giao điểm là $f'(x_0)(x - x_0) + f(x_0) = f(x) \quad (*)$. Do đa thức $f(x) - f(x_0)$ chia hết cho $x - x_0$ nên ta viết $f(x) - f(x_0) = (x - x_0)g(x)$. Đạo hàm hai vế của đẳng thức này, ta được $f'(x) = (x - x_0)g'(x) + g(x)$. Cho $x = x_0$, ta có ngay $f'(x_0) = g(x_0)$, thay lại vào $(*)$, ta có:
$$(x - x_0)g(x) = g(x_0)(x - x_0) \text{ hay } (x - x_0)(g(x) - g(x_0)) = 0.$$
Điều này cho thấy PT $(*)$ có nghiệm kép (hoặc nghiệm bội ba trở lên) là $x = x_0$.

*Chú ý rằng kết quả này cũng đúng đối với các hàm phân thức hữu tỷ.*

**Tính chất.** *Giả sử hàm số $f(x)$ liên tục trên $D$, đạt cực trị tại $x = x_0 \in D$ và tồn tại đạo hàm $f'(x_0)$. Khi đó, tiếp tuyến tại $x_0$ sẽ song song hoặc trùng với trục hoành $Ox$.*

**Chứng minh.** Theo giả thiết thì ta sẽ có $f'(x_0) = 0$ và từ đó, hệ số góc của tiếp tuyến tương ứng là $0$ nên ta suy ra ngay kết quả trên.

## II. Các bài toán chọn lọc

### Bài 1

Cho hàm số $f(x)$ liên tục, có đạo hàm cấp hai là $f''(x) = x^2\cos x$. Hỏi trên miền $[2; 4]$, tiếp tuyến của đồ thị $y = f(x)$ tại điểm có hoành độ bằng bao nhiêu thì hệ số góc lớn nhất?

**Lời giải.** Câu trả lời là $x = 2$. Chú ý rằng $[2; 4] \subset \left(\frac{\pi}{2}; \frac{3\pi}{2}\right)$ nên $f''(x) = x^2\cos x < 0, \forall x \in [2; 4]$ và $f'(x)$ nghịch biến. Hệ số góc của tiếp tuyến của đồ thị $y = f(x)$ tại $x_0$ chính là $f'(x_0) \le f'(2), \forall x_0 \in [2; 4]$.

### Bài 2

Viết phương trình tiếp tuyến tại điểm có hoành độ $x = 2020$ của đồ thị hàm số $f(x) = (x-1)(x-2)(x-3)\dots(x-2020)(x-2021)$.

**Lời giải.** Rõ ràng ta cần tính $f'(2020)$ và $f(2020)$. Trước hết, dễ thấy rằng $f(2020) = 0$. Ngoài ra, đạo hàm của $f(x)$ sẽ gồm tổng của $2021$ số hạng, mà mỗi số hạng gồm tích của $2020$ thừa số. Khi thay $x = 2020$ vào, hầu hết các số hạng sẽ bằng $0$, chỉ còn duy nhất một số hạng khác $0$, thay $2020$ vào, ta được:
$$f'(2020) = (2020-1)(2020-2)\dots(2020-2019)(2020-2021) = -2019!.$$
Từ đó ta viết được PT tiếp tuyến là $y = -2019!(x - 2020)$.

### Bài 3 (Thi HSG TP. Hồ Chí Minh 2017)

Cho hàm số $f$ xác định, có đạo hàm trên $\mathbb{R}$ thỏa mãn $f^2(-x) = (x^2+2x+4)f(x+2)$ và $f(x) \ne 0, \forall x \in \mathbb{R}$. Viết phương trình tiếp tuyến của đồ thị hàm số tại điểm có hoành độ $x = 0$.

**Lời giải.** Thay $x = 0$ và $x = -2$, ta có $f^2(0) = 4f(2)$ và $f^2(2) = 4f(0)$. Suy ra $f^4(0) = 16f^2(2) = 64f(0) \Rightarrow f(0) = 4$ và $f(2) = 4$. Đạo hàm hai vế của đẳng thức đã cho, ta có:
$$-2f'(-x) \cdot f(-x) = (2x+2)f(x+2) + (x^2+2x+4)f'(x+2).$$
Lại thay $x = 0$ và $x = -2$, ta có:
$$-2f'(0)f(0) = 2f(2) + 4f'(2) \quad \text{và} \quad -2f'(2)f(2) = -2f(0) + 4f'(0)$$
hay $-2f'(0) = 2 + f'(2)$ và $-2f'(2) = -2 + f'(0)$. Giải hệ này, ta được $f'(0) = -2$. Vậy PT tiếp tuyến cần tìm là $y = -2(x-0) + 4$ hay $y = -2x + 4$.

### Bài 4

Cho các hàm số $y = f(x)$, $y = f(f(x))$, $y = f(x^2+4)$ có các đồ thị lần lượt là $(C_1), (C_2), (C_3)$. Đường thẳng $x = 2$ cắt $(C_1), (C_2), (C_3)$ theo thứ tự tại $M, N, P$. Biết rằng phương trình tiếp tuyến của $(C_1)$ tại $M$ và của $(C_2)$ tại $N$ lần lượt là $y = 3x + 2$ và $y = 12x - 5$. Viết phương trình tiếp tuyến của $(C_3)$ tại $P$.

**Lời giải.** Ta có PT tiếp tuyến của $(C_1)$ tại $M$ là $y = 3(x-2) + 8$ nên $f'(2) = 3$ và $f(2) = 8$. Tương tự, PT tiếp tuyến của $(C_2)$ tại $N$ là $y = 12(x-2) + 19$ nên $f'(2) \cdot f'(f(2)) = 12$ và $f(f(2)) = 19$. Do $f'(2) = 3$ nên $f'(f(2)) = 4$. Suy ra $f(8) = 19$ và $f'(8) = 4$.

Chú ý rằng $(f(x^2+4))' = 2xf'(x^2+4)$ nên hệ số góc của tiếp tuyến $(C_3)$ tại $P$ là $k = 4f'(8) = 16$. Từ đó, PT tiếp tuyến cần tìm là $y = 16(x-2) + 19 = 16x - 13$.

### Bài 5 (Thi HSG TP. Hồ Chí Minh 2019)

Cho hàm số $y = (x^2-1)^2$ có đồ thị $(C)$. Xét điểm $M$ di chuyển trên $(C)$ và có hoành độ $a \in (-1; 1)$. Tiếp tuyến của $(C)$ ở $M$ cắt $(C)$ tại hai điểm $A, B$ phân biệt và khác $M$. Tính giá trị lớn nhất của tung độ trung điểm $I$ của đoạn thẳng $AB$.

**Lời giải.** PT tiếp tuyến $(d)$ của $(C)$ ở $M$ là $y = (4a^3 - 4a)(x - a) + a^4 - 2a^2 + 1$ hay $y = (4a^3 - 4a)x - 3a^4 + 2a^2 + 1$. PT hoành độ giao điểm của $(C)$ và $(d)$ là:
$$(x^2-1)^2 = (4a^3 - 4a)x - 3a^4 + 2a^2 + 1 \Leftrightarrow (x-a)^2(x^2 + 2ax + 3a^2 - 2) = 0.$$
Do đó, hoành độ $x_A, x_B$ là nghiệm của PT $x^2 + 2ax + 3a^2 - 2 = 0 \Leftrightarrow (x+a)^2 = 2 - 2a^2$ nên với điều kiện $a \in (-1; 1)$ thì PT có $2$ nghiệm phân biệt. Theo định lý Viète thì $x_A + x_B = -2a, x_Ax_B = 3a^2 - 2$, nên ta tính được $x_A^2 + x_B^2 = 4 - 2a^2$, $x_A^4 + x_B^4 = -2(7a^4 - 4a^2 - 4)$. Tung độ trung điểm $I$ của đoạn thẳng $AB$ là:
$$T = \frac{(x_A^2-1)^2 + (x_B^2-1)^2}{2} = -7a^4 + 6a^2 + 1.$$
Khảo sát hàm số này trên $(-1; 1)$, ta tìm được $\max T = \frac{16}{7}$ đạt được khi $a = \pm\sqrt{\frac{3}{7}}$.

### Bài 6 (Dựa theo đề THPTQG 2018)

Một đường thẳng $(d)$ có hệ số góc bằng $1$ tiếp xúc với đồ thị $(C)$ của hàm số $y = \frac{ax+b}{x-1}$ tại điểm có hoành độ $x = 2$. Tính diện tích hình phẳng tạo bởi đồ thị hai hàm số $(C), (d)$ và hai đường thẳng $x = -1, x = 0$.

**Lời giải.** PT $(d)$ có dạng $y = x + m$, thì vì tính tiếp xúc đã cho nên PT $x + m = \frac{ax+b}{x-1}$ sẽ có nghiệm kép $x = 2$ (vì khi quy đồng lên, ta có phương trình bậc hai), tức là có đẳng thức $x + m - \frac{ax+b}{x-1} = \frac{(x-2)^2}{x-1}$. Đến đây, ta tính được diện tích hình phẳng cần tìm là:
$$S = \int_{-1}^0 \left|(x+m) - \frac{ax+b}{x-1}\right|\,\mathrm{d}x = \int_{-1}^0 \frac{(x-2)^2}{1-x}\,\mathrm{d}x = \frac{7}{2} + \ln 2 \text{ (đvdt)}.$$

### Bài 7 (Thi thử THPTQG 2019)

Xét hàm số $y = f(x)$ với đồ thị $(C)$ và có đạo hàm là $f'(x) = 2x(x-2)(2x+1)$. Xác định hệ số góc $k$ của đường thẳng tiếp xúc với $(C)$ tại hai điểm phân biệt.

**Lời giải.** Vì $f'(x) = 4x^3 - 6x^2 - 4x$ nên ta có $f(x) = x^4 - 2x^3 - 2x^2 + c$ với $c$ là hằng số. Gọi $(d): y = kx + e$ là PT tiếp tuyến cần tìm thì PT hoành độ giao điểm $(C), (d)$ là $x^4 - 2x^3 - 2x^2 + c = kx + e$ sẽ có hai nghiệm bội là $x = m, x = n$ phân biệt; tuy nhiên vì bậc của PT này là $4$ nên hai nghiệm trên đều phải là bội $2$. Ta viết lại:
$$x^4 - 2x^3 - 2x^2 - kx + c - e = (x-m)^2(x-n)^2.$$
Đồng nhất hệ số $x^3$ và $x^2$ trong đẳng thức trên, ta có:
$$\begin{cases} -2(m+n) = -2 \\ m^2 + n^2 + 4mn = -2 \end{cases} \Rightarrow \begin{cases} m+n = 1 \\ 2mn = -3. \end{cases}$$
Cuối cùng, ta tính được $k$ thông qua hệ số của $x$, cụ thể là $k = 2mn(m+n) = -3$.

### Bài 8

Cho parabol $(P): y = x^2$ và đường cong $(C): y = x^3 - 3x^2 - 9x - 1$. Điểm $A(x_0; y_0)$ nằm trên $(C)$ thỏa mãn tiếp tuyến $(d)$ của $(C)$ tại $A$ cắt $(P)$ tại hai điểm $B, C$ sao cho tam giác $OBC$ cân tại $O$. Tìm tất cả các giá trị có thể có của $x_0$.

**Lời giải.** Ta có nhận xét rằng $\triangle OBC$ cân tại $O$ khi và chỉ khi $BC$ song song với trục $Ox$. Từ đây suy ra tiếp tuyến $(d) \parallel Ox$ kéo theo số $x_0$ phải là điểm cực trị của hàm số $y = x^3 - 3x^2 - 9x - 1$. Ta có $y' = 3x^2 - 6x - 9 = 0 \Leftrightarrow x_0 = -1$ hoặc $x_0 = 3$ *(bản in ghi nhầm là $1$ và $2$; với $x_0 = 3$ thì $y_0 = -28 < 0$ loại, với $x_0 = -1$ thì $y_0 = 4 > 0$ thỏa mãn)*.

### Bài 9 (Thi HSG TP. Hồ Chí Minh 2020)

Cho hàm số $f(x) = \frac{1}{2}x^2 - mx$ và $g(x) = \frac{x-m}{x-1}$, tham số $m \ne 1$ lần lượt có đồ thị là $(C_1), (C_2)$. Biết rằng tồn tại đúng hai số $x_0 \in (2; 3)$ sao cho nếu gọi $d_1, d_2$ là tiếp tuyến tại các điểm có hoành độ $x_0$ thuộc $(C_1), (C_2)$ và $d_1, d_2$ cắt nhau ở $A$, còn $d_1, d_2$ cắt trục $Ox$ ở $B, C$ thì $AB = AC$. Tìm tất cả các giá trị $m$.

**Lời giải.** Ta biết rằng hệ số góc của $AB, AC$ lần lượt là $f'(x_0), g'(x_0)$. Ngoài ra, tam giác $ABC$ cân tại $A$ khi và chỉ khi hai hệ số góc trên là đối nhau và $\ne 0$ nên ta cần có $f'(x_0) = -g'(x_0) \ne 0$. Ta đưa về bài toán tìm $m$ để PT trên có $2$ nghiệm phân biệt.

Ta có $f'(x) = x - m$ và $g'(x) = \frac{m-1}{(x-1)^2}$ nên ta có PT:
$$m - x_0 = \frac{m-1}{(x_0-1)^2} \ne 0 \Leftrightarrow m = x_0 + \frac{x_0 - 1}{x_0^2 - 2x_0}.$$
Xét hàm số $h(t) = t + \frac{t-1}{t^2-2t}$ với $t \in (2; 3)$. Ta có:
$$h'(t) = 1 - \frac{t^2 - 2t + 2}{t^2(t-2)^2} = \frac{(t-1)^2(t^2 - 2t - 2)}{t^2(t-2)^2}.$$
Suy ra $h'(t) = 0 \Leftrightarrow t = 1 + \sqrt{3} \in (2; 3)$. Khảo sát hàm này trên $(2; 3)$, ta thấy tất cả các giá trị cần tìm của $m$ là $1 + \frac{3\sqrt{3}}{2} < m < \frac{11}{3}$.

### Bài 10

Xét $m$ là tham số thực thay đổi sao cho đồ thị $(C)$ của hàm số $y = x^3 - 3x^2 + m$ có hai điểm cực trị là $A, B$. Gọi $d_1, d_2$ lần lượt là hai tiếp tuyến kẻ từ $A, B$ đến $(C)$ và $d_1, d_2$ không song song với trục hoành $Ox$. Chứng minh rằng $d_1 \parallel d_2$ và tìm $m$ sao cho gốc tọa độ $O$ cách đều hai đường thẳng đó *(trong lời giải bản in có đánh máy hàm $y = \frac{1}{3}x^3 - \dots$ ở đoạn tính $B$, kết quả cho điều kiện hai tiếp tuyến song song nằm hai phía gốc tọa độ)*.

**Lời giải.** Ta có $y' = 3x^2 - 6x$ nên $y' = 0 \Leftrightarrow x = 0 \Rightarrow y = m$ hoặc $x = 2 \Rightarrow y = m - 4$. Gọi $x_0$ là hoành độ tiếp điểm của tiếp tuyến của $(C)$ thì $(d): y = (3x_0^2 - 6x_0)(x - x_0) + (x_0^3 - 3x_0^2 + m)$.
- Nếu $(d)$ qua $A(0; m)$ thì $m = (3x_0^2 - 6x_0)(-x_0) + (x_0^3 - 3x_0^2 + m), x_0 \ne 0$. Giải được $x_0 = \frac{3}{2}$.
- Nếu $(d)$ qua $B(2; m-4)$ thì giải được $x_0 = \frac{1}{2}$.

Từ đó thay vào PT tiếp tuyến ta thu được hai đường thẳng song song $d_1 \parallel d_2$ (cùng hệ số góc $-\frac{9}{4}$). Để $O(0; 0)$ cách đều hai đường thẳng song song này, trung điểm của hai giao điểm với trục tung phải là gốc tọa độ $O$.

### Bài 11

Cho hàm số $y = x^3 - 3x + 1$ có đồ thị $(C)$. Xét các điểm $A, B$ thay đổi thuộc $(C)$, $A$ thuộc góc phần tư thứ nhất của hệ trục tọa độ sao cho tiếp tuyến của $(C)$ tại $A, B$ song song nhau và cắt trục tung lần lượt ở $E, F$. Hỏi có bao nhiêu cặp điểm $A, B$ có hoành độ nguyên để $EF < 2021$?

**Lời giải.** Ta có $y' = 3x^2 - 3$ nên theo đề bài ta có $y'(x_A) = y'(x_B), x_A \ne x_B \Leftrightarrow x_A = -x_B$. PT tiếp tuyến tại $A$ là $y = (3x_A^2 - 3)(x - x_A) + y_A$ nên ta có ngay $y_E = -2x_A^3 + 1$. Tương tự $y_F = -2x_B^3 + 1$ nên $EF = 2|x_A^3 - x_B^3| = 4|x_A|^3 = 4x_A^3$ (do $x_A > 0$). Ta cần có $EF < 2021$ và $y_A > 0$ nên $0 < x_A^3 < \frac{2021}{4}$ và $x_A^3 - 3x_A + 1 > 0$. Từ đó ta thấy $x_A \in \{2, 3, \dots, 7\}$, ứng với mỗi giá trị này, ta tìm được duy nhất một điểm $A$ và $B$, tức là sẽ có $6$ cặp điểm $(A, B)$ thỏa mãn.

### Bài 12

Xét đồ thị $(C)$ của hàm số $f(x) = x^3 + 3ax + b$ với $a, b$ là các số thực và $a < -1$. Gọi $M, N$ là hai điểm phân biệt thuộc $(C)$ sao cho tiếp tuyến với $(C)$ tại hai điểm đó có hệ số góc bằng $3$. Biết khoảng cách từ gốc tọa độ tới đường thẳng $MN$ bằng $1$. Chứng minh rằng $(C)$ cắt trục hoành tại ba điểm phân biệt.

**Lời giải.** Tương tự bài trên, gọi $m = x_M$ và $n = x_N$ thì $m + n = 0$ và $m^2 = n^2 = 1 - a > 0$. Ta có $n - m = 2n$ và $y_N - y_M = 2n^3 + 6an$. Suy ra $\overrightarrow{MN} = (2n; 2n^3 + 6an) \parallel (1; n^2 + 3a) = (1; 2a + 1)$. Từ đó ta viết được PT $MN$ là $(2a+1)(x+n) - (y + n^3 + 3an - b) = 0$.

Khoảng cách từ gốc tọa độ $O$ đến $MN$ là:
$$d[O; MN] = 1 \Leftrightarrow \frac{|(2a+1)n - (n^3 + 3an - b)|}{\sqrt{(2a+1)^2 + 1}} = 1.$$
Chú ý rằng $(2a+1)n - (n^3 + 3an - b) = (2a+1)n - n(2a+1) + b = b$, nên $|b| = \sqrt{4a^2 + 4a + 2}$. Tiếp theo, ta có $f'(x) = 3x^2 + 3a$ nên hoành độ hai điểm cực trị là $x = \pm\sqrt{-a}$ và tương ứng ta tìm được $y_{CD} = -2a\sqrt{-a} + b, y_{CT} = 2a\sqrt{-a} + b$ nên:
$$y_{CD}y_{CT} = 4a^3 + b^2 = 4a^3 + 4a^2 + 4a + 2.$$
Xét hàm số $g(a) = 4a^3 + 4a^2 + 4a + 2$ với $a < -1$ thì $g'(a) = 12a^2 + 8a + 4 > 0, \forall a \in \mathbb{R}$ nên hàm số $g$ đồng biến và $g(a) < g(-1) < 0$. Điều này chứng tỏ $y_{CD}y_{CT} < 0$. Vì hai điểm cực trị nằm khác phía với $Ox$ nên $(C)$ cắt $Ox$ tại ba điểm phân biệt.

### Bài 13 (Thi thử ĐH của trường PTNK, ĐHQG TP. Hồ Chí Minh 2016)

Với $m$ là tham số thực, xét hàm số sau với đồ thị $(C)$:
$$f(x) = \frac{1}{5}(m-1)x^5 + (m+1)x^2 + (3m-3)x.$$
Giả sử tồn tại hai điểm $A, B$ thuộc $(C)$ mà tiếp tuyến của $(C)$ tại $A, B$ vuông góc với nhau. Chứng minh rằng $\frac{1}{3} < m < 3$.

**Lời giải.** Ta có $f'(x) = (m-1)x^4 + 2(m+1)x + (3m-3)$. Do tồn tại $A, B \in (C)$ mà tiếp tuyến của $(C)$ tại $A, B$ vuông góc với nhau nên tích hệ số góc của chúng là $-1$, suy ra $f'(x_A)f'(x_B) = -1$ hay hai số $f'(x_A), f'(x_B)$ trái dấu nhau. Theo định lý hàm liên tục thì PT $f'(x) = 0$ phải có nghiệm. Mặt khác, ta có:
$$f'(x) = 0 \Leftrightarrow (m-1)x^4 + 2(m+1)x + (3m-3) = 0 \text{ hay } m = \frac{x^4 - 2x + 3}{x^4 + 2x + 3} = 1 - \frac{4x}{x^4 + 2x + 3}.$$
Theo BĐT Cauchy thì $x^4 + 3 = x^4 + 1 + 1 + 1 \ge 4|x|$ nên $x^4 + 2x + 3 > 0, \forall x$. Do đó:
$$\begin{cases} x^4 + 2x + 3 \ge -2x \\ x^4 + 2x + 3 \ge 6x \end{cases} \Leftrightarrow \begin{cases} \frac{4x}{x^4+2x+3} \le \frac{2}{3} \\ \frac{4x}{x^4+2x+3} \ge -2. \end{cases}$$
Suy ra $1 - \frac{2}{3} \le m \le 1 - (-2) \Leftrightarrow \frac{1}{3} \le m \le 3$. Ứng với $m = 3$, ta có $f'(x) = 2x^4 + 8x + 6 = 2(x+1)^2(x^2-2x+3) \ge 0, \forall x$ nên không thỏa mãn. Tương tự với $m = \frac{1}{3}$ thì $f'(x) = -\frac{2}{3}(x-1)^2(x^2+2x+3) \le 0$, cũng không thỏa mãn. Vậy nên ta có $\frac{1}{3} < m < 3$.

## III. Bài tập tự luyện

1. Cho hàm số $y = x^3 + mx + 1 - m$ có đồ thị $(C)$, tiếp tuyến của $(C)$ tại $A(1; 2)$, cắt $(C)$ tại $B$. Gọi $S$ là tập hợp $m$ thỏa mãn $AB = 3\sqrt{2}$. Tính tổng các phần tử của $S$.
   **A.** $2$ &emsp; **B.** $1$ &emsp; **C.** $-6$ &emsp; **D.** $-8$.
2. Cho hàm số $f(x) = (1+x^2)^5$, viết phương trình tiếp tuyến của đồ thị hàm số tại $x_0$ thỏa mãn $f^{(9)}(x_0) = 10!$, với $f^{(9)}(x_0)$ là đạo hàm cấp $9$ của $f(x)$ tại $x = x_0$.
   **A.** $y = 160x + 32$ &emsp; **B.** $y = 160x - 128$ &emsp; **C.** $y = 160x + 128$ &emsp; **D.** $y = 160x - 32$.
3. Cho hàm số $y = x^3 + m$. Gọi $d$ là tiếp tuyến của đồ thị hàm số tại điểm $M$ có hoành độ là $1$. Nếu khoảng cách từ $O$ đến $d$ là $\sqrt{10}$ thì giá trị của $m$ là bao nhiêu?
   **A.** $m \in \{-8; 12\}$ &emsp; **B.** $m = 12$ &emsp; **C.** $m = \pm 2\sqrt{5}$ &emsp; **D.** $m \in \{-14; 6\}$.
4. Cho hàm số $y = f(x)$ có đồ thị $(C)$, có đạo hàm liên tục trên $\mathbb{R}$ và thỏa mãn $f^3(1-x) + f(1-x^2) = 3x^2 - x$ với mọi $x$. Viết phương trình tiếp tuyến của $(C)$ tại giao điểm của $(C)$ với trục tung.
   **A.** $y = 3x - 4$ &emsp; **B.** $y = x - 1$ &emsp; **C.** $y = -x + 1$ &emsp; **D.** $y = x + 1$.
5. Cho hàm số $y = f(x)$ liên tục trên $\mathbb{R}$ và $f'(-2) = 3$. Tiếp tuyến của đồ thị hàm số $y = f(x)$ tại điểm có hoành độ $x = -2$ là $y = 3x + 4$. Đặt $g(x) = f^2(x)$, tính $g'(-2)$.
   **A.** $-4$ &emsp; **B.** $-12$ &emsp; **C.** $12$ &emsp; **D.** $6$.
6. Cho hàm số $y = \frac{x+2}{x-1}$ có đồ thị $(C)$. Hỏi có tất cả bao nhiêu điểm $A$ thuộc trục tung và tung độ thuộc $[-2021; 2021]$ để từ đó có thể kẻ được hai tiếp tuyến đến $(C)$ mà hai tiếp điểm nằm về hai phía của trục hoành?
   **A.** $2021$ &emsp; **B.** $2019$ &emsp; **C.** $2020$ &emsp; **D.** $2018$.
7. Cho hai đường cong $(H): y = \frac{1}{x}$ và $(C): y = x^3 - 3x^2 - 8x + 1$. Điểm $A(x_0; y_0)$ nằm trên $(C)$ thỏa mãn tiếp tuyến tại $A$ của $(C)$ cắt $(H)$ tại hai điểm $B, C$ sao cho $OB = OC$. Gọi tập giá trị có thể có của $x_0$ là $S$. Tính tích các phần tử của $S$.
   **A.** $0$ &emsp; **B.** $4$ &emsp; **C.** $-3$ &emsp; **D.** $7$.
8. Cho hàm số $y = \frac{x+1}{x+2}$ có đồ thị $(C)$. Xét hai điểm $A, B \in (C)$ sao cho tiếp tuyến của $(C)$ tại hai điểm này song song với nhau. Các tiếp tuyến này cắt hai tiệm cận của $(C)$ tại các điểm $M, N, P, Q$. Tính chu vi nhỏ nhất của tứ giác có các đỉnh là $M, N, P, Q$.
   **A.** $8$ &emsp; **B.** $8\sqrt{2}$ &emsp; **C.** $4\sqrt{2}$ &emsp; **D.** $4$.
