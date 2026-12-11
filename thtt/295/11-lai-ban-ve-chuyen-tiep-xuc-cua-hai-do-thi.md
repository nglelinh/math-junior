---
layout: thtt_article
title: "Lại bàn về chuyện tiếp xúc của hai đồ thị"
slug: "11-lai-ban-ve-chuyen-tiep-xuc-cua-hai-do-thi"
section: "Diễn đàn dạy học toán"
author: "Lê Thống Nhất"
issue: 295
month: "01"
year: 2002
magazine_pages: "22–23"
pages: "22–23"
lang: vi
permalink: /thtt/295/11-lai-ban-ve-chuyen-tiep-xuc-cua-hai-do-thi/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/295/photos/banner-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy và học toán">
</figure>

Sau khi đăng bài *"Bài toán tiếp tuyến khi không dùng phương pháp nghiệm kép"* trên TH&TT số 294, Tòa soạn nhận được nhiều ý kiến hoan nghênh của đông đảo bạn đọc vì vấn đề "tiếp xúc" đang là nỗi "bức xúc" của nhiều giáo viên và học sinh THPT. Trước đó, có ý kiến cho rằng: Nếu bỏ "phương pháp nghiệm kép" thì một số bài toán trước đây dùng phương pháp này sẽ phải ... bó tay!

Chúng tôi xin bàn thêm về kĩ thuật giải một số bài toán này, qua thư yêu cầu của nhiều bạn.

**Bài toán 1.** *Tìm $m$ để đồ thị hàm số $y = (x + 2)(x^2 - mx + m^2 - 3)$ tiếp xúc với trục hoành.*

**Lời giải.** Đồ thị hàm số tiếp xúc với trục hoành $\iff$ Hệ phương trình ẩn $x$ sau đây có nghiệm:
$$\begin{cases} f(x) = 0 \\ f'(x) = 0. \end{cases} \qquad \text{(I)}$$
Ta thấy hệ (I) có thể viết về dạng:
$$\begin{cases} (x + 2)(x^2 - mx + m^2 - 3) = 0 \\ (x^2 - mx + m^2 - 3) + (x + 2)(2x - m) = 0 \end{cases}$$
$$\iff \left[\begin{array}{l}
\begin{cases} x + 2 = 0 \\ x^2 - mx + m^2 - 3 = 0 \end{cases} \quad \text{(II)} \\[10pt]
\begin{cases} x^2 - mx + m^2 - 3 = 0 \\ (x + 2)(2x - m) = 0. \end{cases} \quad \text{(III)}
\end{array}\right.$$
Nếu đặt $t(x) = x^2 - mx + m^2 - 3$ thì hệ (I) có nghiệm $\iff$ Hệ (II) hoặc (III) có nghiệm $\iff t(x)$ có nghiệm $x = -2$ hoặc $x = \dfrac{m}{2}$
$$\iff \left[\begin{array}{l} t(-2) = 0 \\ t\!\left(\dfrac{m}{2}\right) = 0 \end{array}\right. \iff \left[\begin{array}{l} m^2 + 2m + 1 = 0 \\ \dfrac{3}{4}m^2 - 3 = 0 \end{array}\right. \iff \left[\begin{array}{l} m = -1 \\ m = \pm 2. \end{array}\right.$$

*Chú ý.* Nếu lưu ý điều kiện $t\!\left(\dfrac{m}{2}\right) = 0$ cũng chính là điều kiện để $t(x)$ có nghiệm kép thì lời giải trên đã "gặp" lời giải trước đây.

**Bài toán 2.** *Tìm trên đường thẳng $y = 4$ tất cả các điểm mà từ đó kẻ được $2$ tiếp tuyến tới đồ thị $y = \dfrac{x^2}{x - 1}$ và hai tiếp tuyến lập với nhau góc $45^\circ$.* *(Đây là một bài trong đề thi tuyển sinh của ĐHQG, HVNH năm 2001 và tương tự một bài trong đề 17 của Bộ Đề thi tuyển sinh.)*

**Lời giải.**

*Cách 1.* Nhận xét $y = 4$ chính là một tiếp tuyến của đồ thị nên các điểm cần tìm chính là giao điểm của tiếp tuyến có hệ số góc bằng $1$ hoặc $-1$ với đường thẳng $y = 4$. Phương trình $f'(x) = 1$ vô nghiệm, phương trình $f'(x) = -1$ có $2$ nghiệm $x = 1 \pm \dfrac{\sqrt{2}}{2}$ và từ đó có $2$ tiếp tuyến hệ số góc bằng $-1$ là $y = -x + 3 \pm 2\sqrt{2}$. Xét giao của các tiếp tuyến này với đường $y = 4$ ta có các điểm cần tìm với hoành độ là $x = -1 \pm 2\sqrt{2}$ *(Đây chính là đáp án của kì thi).*

*(Nếu không biết $y = 4$ là một tiếp tuyến và không được công nhận: từ một điểm chỉ kẻ được không quá $2$ tiếp tuyến đến đồ thị, thì rõ ràng là không "nghĩ ra" được và không thể "làm" như cách 1.)*

*Cách 2.* Gọi $N(n; 4)$ là điểm thuộc đường thẳng $y = 4$ thì phương trình đường thẳng đi qua $N$ là $y = k(x - n) + 4$.

Đường thẳng này là tiếp tuyến của đồ thị $y = f(x) \iff$ Hệ $\begin{cases} f(x) = k(x - n) + 4 \\ f'(x) = k \end{cases}$ có nghiệm.

Viết hệ trên về dạng:
$$\begin{cases} (x - 1) + 2 + \dfrac{1}{x - 1} = k(x - 1) + 4 - k(n - 1) \\ 1 - \dfrac{1}{(x - 1)^2} = k \end{cases}$$
$$\iff \begin{cases} \dfrac{1}{(x - 1)^2} + [k(n - 1) - 2]\cdot\dfrac{1}{x - 1} + (1 - k) = 0 \\ \dfrac{1}{(x - 1)^2} = 1 - k \end{cases}$$
$$\iff \begin{cases} \dfrac{1}{(x - 1)^2} = 1 - k & (1) \\ [k(n - 1) - 2]\dfrac{1}{x - 1} = 2k - 2. & (2) \end{cases}$$
Từ hệ ta có $k \ne 1 \implies k(n - 1) - 2 \ne 0$. Từ (2) ta có $\dfrac{1}{x - 1} = \dfrac{2k - 2}{k(n - 1) - 2}$. Thay vào (1) thì hệ có nghiệm $\iff$
$$\left[\frac{2k - 2}{k(n - 1) - 2}\right]^2 = 1 - k \quad \text{với } k \ne 1.$$
Với $k \ne 1$, điều kiện trên trở thành:
$$4(1 - k) = [k(n - 1) - 2]^2 \iff k\big[k(n - 1)^2 - 4(n - 2)\big] = 0.$$
Phương trình này có nghiệm $k = 0$ với mọi $n$ tức là từ $N$ luôn kẻ được tiếp tuyến $y = 4$ tới đồ thị. Nhận xét: $t(k) = k(n - 1)^2 - 4(n - 2)$ có không quá $1$ nghiệm đối với ẩn $k$ nên từ $N$ kẻ được $2$ tiếp tuyến lập với nhau góc $45^\circ$ khi và chỉ khi $t(k)$ có nghiệm $k = -1$ (vì $k \ne 1$) $\iff t(-1) = 0 \iff n^2 + 2n - 7 = 0 \iff n = -1 \pm 2\sqrt{2}$.

Ta có $2$ điểm $N_1(-1 - 2\sqrt{2}; 4)$ và $N_2(-1 + 2\sqrt{2}; 4)$ thỏa mãn bài toán.

**Bài toán 3.** *Tìm tiếp tuyến cố định của họ đồ thị $y = \dfrac{(m + 1)x + m}{x + m}$ với $m \ne 0$.*

**Lời giải.** Ta có $y = ax + b$ là tiếp tuyến cố định của họ đồ thị $\iff$ Hệ phương trình
$$\begin{cases} f(x) = ax + b \\ f'(x) = a \end{cases}$$
có nghiệm với mọi giá trị $m \ne 0$. Viết hệ về dạng:
$$\begin{cases} m + 1 - \dfrac{m^2}{x + m} = ax + b \\ \dfrac{m^2}{(x + m)^2} = a \end{cases} \iff \begin{cases} m + 1 - \dfrac{m^2}{x + m} = a(x + m) + (b - am) \\ \dfrac{m^2}{(x + m)^2} = a \end{cases}$$
$$\iff \begin{cases} \dfrac{m^2}{(x + m)^2} + [(b - 1) - m(a + 1)]\dfrac{1}{x + m} + a = 0 \\ \dfrac{m^2}{(x + m)^2} = a \end{cases} \iff \begin{cases} \dfrac{m^2}{(x + m)^2} = a & (1) \\ [(b - 1) - m(a + 1)]\dfrac{1}{x + m} = -2a. & (2) \end{cases}$$
Từ (1) và $m \ne 0$ ta có $a > 0$, kết hợp với (2) thì $(b - 1) - m(a + 1) \ne 0$.

Từ (2) ta có $\dfrac{1}{x + m} = \dfrac{-2a}{(b - 1) - m(a + 1)}$. Thay vào (1) sẽ được:
$$\frac{4a^2 m^2}{[(b - 1) - m(a + 1)]^2} = a. \qquad (3)$$
Với $a > 0$ thì (3) trở thành:
$$4am^2 = [(b - 1) - m(a + 1)]^2 \iff m^2(a - 1)^2 - 2m(b - 1)(a + 1) + (b - 1)^2 = 0.$$
Phương trình này thỏa mãn với mọi $m \ne 0$
$$\iff \begin{cases} (a - 1)^2 = 0 \\ -2(b - 1)(a + 1) = 0 \\ (b - 1)^2 = 0 \end{cases} \iff a = b = 1.$$
Do đó: Họ đồ thị có duy nhất tiếp tuyến cố định $y = x + 1$.

Tòa soạn tiếp tục mong nhận được ý kiến trao đổi và những băn khoăn của các bạn về vấn đề này. Cảm ơn sự tham gia của các bạn.
