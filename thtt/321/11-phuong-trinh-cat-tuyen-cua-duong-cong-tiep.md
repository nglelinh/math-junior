---
layout: thtt_article
title: "Phương trình cát tuyến của đường cong (Tiếp theo số báo 320 tháng 2–2004)"
slug: "11-phuong-trinh-cat-tuyen-cua-duong-cong-tiep"
section: "Phương pháp giải toán"
author: "Phạm Quốc Phong (GV THPT Hồng Lĩnh, Hà Tĩnh)"
issue: 321
month: "03"
year: 2004
magazine_pages: "11–13"
pages: "11–13"
lang: vi
permalink: /thtt/321/11-phuong-trinh-cat-tuyen-cua-duong-cong-tiep/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/321/photos/banner-phuong-phap-giai-toan.webp' | relative_url }}" alt="Chuyên mục Phương pháp giải toán">
</figure>

**Ví dụ 3.** Cho họ đường cong $(\mathscr{C}_m)$ với $m$ là tham số:
$$y = 5mx^2 - m(x + 13) + \frac{13x - 25}{x^2 - x + 1} \qquad (1)$$
*Tìm PT đường thẳng luôn cắt họ $(\mathscr{C}_m)$ tại hai điểm cố định.*

*Lời giải.* Tập xác định là $\mathbb{R}$ vì $x^2 - x + 1 > 0$ với mọi $x \in \mathbb{R}$.

Viết lại $(1)$ dưới dạng:
$$y = m(5x^2 - x - 13) + \frac{13x - 25}{x^2 - x + 1}$$

Tọa độ các điểm cố định là nghiệm của hệ PT:
$$(*) \begin{cases} y = \dfrac{13x - 25}{x^2 - x + 1} & (2) \\ 5x^2 - x - 13 = 0 & (3) \end{cases}$$

PT hoành độ $(3)$ có hai nghiệm phân biệt (do $ac < 0$) nên họ $(\mathscr{C}_m)$ có 2 điểm cố định.

PT hệ quả của hệ PT $(*)$ là:
$$y = \frac{13x - 25}{x^2 - x + 1} + \frac{P(x)(5x^2 - x - 13)}{x^2 - x + 1}$$
hay
$$y = \frac{13x - 25 + P(x)(5x^2 - x - 13)}{x^2 - x + 1}.$$

Để vế phải của $y$ có dạng nhị thức bậc nhất ta đặt $P(x) = ax + b$ rồi chia tử thức cho mẫu thức được:
$$\begin{aligned}
&5ax^3 + (-a + 5b)x^2 + (-13a - b + 13)x - 13b - 25 \\
&= (x^2 - x + 1)(5ax + 4a + 5b) + (-14a + 4b + 13)x - 4a - 18b - 25.
\end{aligned}$$

Cho đa thức dư bằng $0$, nghĩa là giải hệ PT:
$$\begin{cases} -14a + 4b + 13 = 0 \\ -4a - 18b - 25 = 0 \end{cases}$$
được $a = 1/2, b = -3/2$, thay vào đa thức thương được $y = \dfrac{5}{2}x - \dfrac{11}{2}$, đó là PT đường thẳng cắt họ $(\mathscr{C}_m)$ tại hai điểm cố định. *(Lưu ý: bản in trên báo ghi nhầm mẫu số $x$ thay vì $2$ ở $\frac{5}{2}x$).*

**Ví dụ 4.** Cho hàm số $f(x) = \dfrac{x^2 + x + m}{x^2 - 1}$. *Viết PT đường thẳng nối các điểm cực đại, cực tiểu của nó.*

*Lời giải.* Hàm số xác định với mọi $x \neq \pm 1$.
$$f'(x) = \frac{-x^2 - 2(m + 1)x - 1}{(x^2 - 1)^2}$$

Đặt $h(x) = x^2 + 2(m + 1)x + 1$.

Hàm số có cực đại, cực tiểu $\Leftrightarrow$ PT $f'(x) = 0$ có hai nghiệm phân biệt khác $\pm 1 \Leftrightarrow h(x) = 0$ có hai nghiệm phân biệt khác $\pm 1$:
$$\Leftrightarrow \begin{cases} \Delta'_h > 0 \\ h(\pm 1) \neq 0 \end{cases} \Leftrightarrow \left[ \begin{aligned} &-2 \neq m < 0 \\ &m > 2 \end{aligned} \right. \qquad (1)$$
*(Lưu ý: $\Delta'_h = (m+1)^2 - 1 = m(m+2) > 0 \Leftrightarrow m < -2$ hoặc $m > 0$, kết hợp $h(\pm 1) \neq 0 \Leftrightarrow m \neq 0, m \neq -2$).*

Tọa độ hai điểm cực trị là nghiệm của hệ:
$$\begin{cases} y = f(x) \\ f'(x) = 0 \end{cases} \Rightarrow \begin{cases} y = f(x) \\ h(x) = 0 \end{cases} \qquad (*)$$

PT hệ quả $y = f(x) + Q(x)h(x)$ của hệ PT $(*)$ có dạng:
$$y = \frac{x^2 + x + m + (ax + b)(x^2 + 2(m + 1)x + 1)}{x^2 - 1}$$

Cần chọn $a, b$ để tử thức chia hết cho mẫu thức. Ta có:
$$\begin{aligned}
&ax^3 + (2a + 2am + b + 1)x^2 + (a + 2bm + b + 1)x + b + m \\
&= (x^2 - 1)(ax + 2a + 2am + b + 1) + (2a + 2bm + 2b + 1)x + 2a + 2am + 2b + m + 1.
\end{aligned}$$

Cho đa thức dư bằng $0$, nghĩa là giải hệ PT:
$$\begin{cases} 2a + 2bm + 2b + 1 = 0 \\ 2a + 2am + 2b + m + 1 = 0 \end{cases} \qquad (2)$$
ta được $2a = 2b - 1$ thay vào $(2)$ được $b(m + 2) = 0$. Vì $m + 2 \neq 0$ theo $(1)$ nên $b = 0 \Rightarrow a = -1/2$, thay vào đa thức thương được $y = -\dfrac{1}{2}x - m$, đó là PT đường thẳng nối điểm cực đại và điểm cực tiểu của đồ thị hàm số đã cho.

### Cát số và cát tuyến của Hypebol

**Bài toán.** *Tìm PT đường thẳng $(D)$ cắt hypebol $(H): y = \dfrac{ax^2 + bx + c}{px + q}$ tại hai điểm có hoành độ thỏa mãn PT $a'x^2 + b'x + c' = 0$, trong đó $a, a'$ đều khác $0$.*

*Lời giải.* Đặt $f(x) = ax^2 + bx + c$; $g(x) = a'x^2 + b'x + c'$ thì $\Delta_g > 0$ theo giả thiết. Cũng giả sử rằng $f(-q/p) \neq 0$ và $g(-q/p) \neq 0$ vì hypebol $(H)$ không xác định tại $x = -q/p$.

Tọa độ giao điểm của $(D)$ và $(H)$ là nghiệm của hệ:
$$\begin{cases} y = \dfrac{f(x)}{px + q} \\ g(x) = 0 \end{cases}$$
$\Rightarrow$ Tọa độ giao điểm là nghiệm của PT hệ quả:
$$y = \frac{f(x) - \theta g(x)}{px + q}.$$

Nếu chọn $\theta = \dfrac{f(-q/p)}{g(-q/p)} = \dfrac{aq^2 - bpq + cp^2}{a'q^2 - b'pq + c'p^2}$ thì sau khi biến đổi (dành cho bạn đọc) $f(x) - \theta g(x)$ chia hết cho $px + q$, do đó $y = \dfrac{f(x) - \theta g(x)}{px + q}$ chính là phương trình đường thẳng cần tìm.

Ta gọi số $\theta = \dfrac{f(-q/p)}{g(-q/p)}$ là **cát số** của hypebol $(H)$ tại $g(x) = 0$.

**Ví dụ 5.** *Viết phương trình đường thẳng đi qua các điểm cực đại, cực tiểu của hàm số*
$$y = \frac{x^2 + mx - 8}{x - m}.$$

*Lời giải.* Hàm số xác định với mọi $x \neq m$.

Có $y' = \dfrac{x^2 - 2mx - m^2 + 8}{(x - m)^2}$.

Điều kiện để có cực trị: $y' = 0$ có 2 nghiệm phân biệt khác $m \Leftrightarrow |m| > 2$.

Tọa độ các điểm cực trị là nghiệm của hệ:
$$\begin{cases} y = \dfrac{x^2 + mx - 8}{x - m} \\ x^2 - 2mx - m^2 + 8 = 0 \end{cases} \qquad (*)$$

Đặt $f(x) = x^2 + mx - 8$ và $g(x) = x^2 - 2mx - m^2 + 8$.

Tính được cát số $\theta = \dfrac{f(m)}{g(m)} = -1$. Tọa độ các điểm cực trị là nghiệm của PT hệ quả của hệ $(*)$:
$$y = \frac{(x^2 + mx - 8) + 1 \cdot (x^2 - 2mx - m^2 + 8)}{x - m} \Leftrightarrow y = 2x + m.$$
Đây là PT đường thẳng cần tìm.

*Chú ý.* Trong trường hợp cát tuyến là đường thẳng qua các điểm cực trị, ta còn có công thức $y = \dfrac{u'}{v'}$ *(bản in ghi $y = \frac{u'}{u}$)*. Bạn cần nhớ rằng khi sử dụng công thức này phải trình bày bài chứng minh. Chỉ nên dùng nó để kiểm tra kết quả thì tốt hơn.

**Ví dụ 6.** Cho hypebol $(H)$:
$$y = \frac{x^2 + 2x + 2}{x + 1}.$$
*Gọi $(d)$ là đường thẳng đi qua 2 điểm phân biệt $A$ và $B$ thuộc $(H)$ mà tại đó tiếp tuyến của $(H)$ song song với nhau.*
1. *Chứng tỏ cát số $\theta$ của $(H)$ không phụ thuộc vào vị trí tiếp điểm $A$ và $B$.*
2. *Viết phương trình đường thẳng $(d)$.*
3. *Viết phương trình đường thẳng nối các điểm cực đại, cực tiểu của $(H)$.*

*Lời giải.* Hàm số xác định với mọi $x \neq -1$.

Có $y' = \dfrac{x^2 + 2x}{(x + 1)^2}$; $y' = k \Leftrightarrow \dfrac{x^2 + 2x}{(x + 1)^2} = k \Rightarrow (1 - k)x^2 + 2(1 - k)x - k = 0$.

1) Gọi $k$ là hệ số góc của tiếp tuyến tại $A, B$. Từ giả thiết suy ra tọa độ $A, B$ là nghiệm của hệ:
$$\begin{cases} y = \dfrac{x^2 + 2x + 2}{x + 1} \\ y' = k \end{cases} \Leftrightarrow \begin{cases} y = \dfrac{x^2 + 2x + 2}{x + 1} & (1) \\ x^2 + 2x - k(x + 1)^2 = 0 & (2) \end{cases}$$

Đặt $f(x) = x^2 + 2x + 2$; $g(x) = (1 - k)x^2 + 2(1 - k)x - k$.

Hai điểm $A, B$ tồn tại $\Leftrightarrow$ PT $(2)$ có 2 nghiệm phân biệt khác $-1 \Leftrightarrow \begin{cases} \Delta_g > 0 \\ g(-1) \neq 0 \end{cases} \Leftrightarrow k < 1$.

Thấy rằng $\theta = \dfrac{f(-1)}{g(-1)} = -1$ (const) (đpcm).

2)
$$y = \frac{(x^2 + 2x + 2) + 1 \cdot [(1 - k)x^2 + 2(1 - k)x - k]}{x + 1} \Rightarrow y = (2 - k)(x + 1) \qquad (3)$$
Vậy $(3)$ là PT đường thẳng cần tìm.

3) Khi $k = 0$ có $y' = 0 \Rightarrow A, B$ trở thành điểm cực đại, cực tiểu của $(H)$ và PT $(3)$ có dạng $y = 2(x + 1)$. Đó chính là PT đường thẳng đi qua các điểm cực đại, cực tiểu của hypebol $(H)$.

*Chú ý.* Ta có công thức $y = \dfrac{f(x) - \theta \cdot g(x)}{px + q}$ để viết phương trình cát tuyến của hypebol. Chỉ cần tính cát số là có ngay phương trình cát tuyến cần tìm. Nói riêng PT đường thẳng nối các điểm cực đại, cực tiểu của đường hypebol là trường hợp đặc biệt của PT cát tuyến khi trong hệ đặc trưng PT $g(x) = 0 \Leftrightarrow y' = 0$. Hi vọng công thức trên giúp bạn bớt đi các phép toán không cần thiết, trình bày ngắn gọn lời giải bài toán.

### BÀI TẬP ĐỀ NGHỊ

**Bài 1.** Chứng minh các hàm số sau có 3 điểm uốn thẳng hàng:
1) $y = \dfrac{2x + 1}{x^2 + x + 1}$ \qquad 2) $y = \dfrac{x + 1}{x^2 + 1}$

**Bài 2.** Viết PT đường thẳng qua các điểm cố định của họ đường cong:
$$(\mathscr{C}_m): y = x^3 + mx^2 - 9x - 9m.$$

**Bài 3.** Gọi $A, B$ là các tiếp điểm kẻ từ $M(3; -3)$ tới elip $(\mathscr{E}): \dfrac{x^2}{14} + \dfrac{y^2}{9} = 1$.
1) Tính độ dài đường cao kẻ từ $M$ của $\triangle MAB$. *(Bản in ghi nhầm $\triangle ABC$).*
2) Viết PT đường tròn tâm $O$ tiếp xúc với đường thẳng $AB$.

**Bài 4.** Cho đường cong $(\mathscr{C}): y = \dfrac{x - 15}{9(x^3 + x^2 + 1)}$. Viết PT đường thẳng cắt $(\mathscr{C})$ tại các điểm có hoành độ thỏa mãn PT $x^2 - x - 7 = 0$.

**Bài 5.** Giả sử đồ thị hàm số $y = \dfrac{x + m}{x^2 + 1}$ có ba điểm uốn. Viết PT các đường thẳng nối các điểm uốn ấy.
