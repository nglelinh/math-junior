---
layout: thtt_article
title: "Bàn luận về cách giải đề thi tuyển sinh đại học môn Toán – Khối A (4.7.2004)"
slug: "05-ban-luan-ve-cach-giai-de-thi-tuyen-sinh-dai-hoc-mon-toan-khoi-a-2004"
section: "Chuẩn bị thi vào Đại học"
author: "Nguyễn Anh Dũng, Đặng Thanh Hải"
issue: 325
month: "07"
year: 2004
magazine_pages: "5–7"
pages: "5–7"
lang: vi
permalink: /thtt/325/05-ban-luan-ve-cach-giai-de-thi-tuyen-sinh-dai-hoc-mon-toan-khoi-a-2004/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/325/photos/banner-chuan-bi-dh.webp' | relative_url }}" alt="Chuyên mục Chuẩn bị thi vào Đại học">
</figure>

Trong bài này, chúng tôi bỏ qua một số câu dễ. Sau khi hướng dẫn giải đề thi, chúng tôi xét các bước giải bài toán tổng quát và đưa ra một số bài luyện tập tương tự.

## Câu I

*Cho hàm số $y = \dfrac{-x^2 + 3x - 3}{2(x - 1)}$ (1).*

1) *Khảo sát hàm số (1).*
2) *Tìm $m$ để đường thẳng $y = m$ cắt đồ thị tại 2 điểm $A, B$ sao cho $AB = 1$.*

**Hướng dẫn giải:**

1) Bạn đọc tự giải.

2) Xét phương trình (PT):
$$\frac{-x^2 + 3x - 3}{2(x - 1)} = m. \tag{1}$$

Nhận thấy $x = 1$ không thỏa mãn PT với mọi $m$. Biến đổi PT ta được:
$$x^2 + (2m - 3)x - 2m + 3 = 0. \tag{2}$$

Từ đó đường thẳng $y = m$ cắt đồ thị của hàm số (HS) tại 2 điểm $A, B$ khi:
$$\Delta > 0 \Leftrightarrow \Delta = (2m - 3)(2m + 1) > 0 \quad \text{hay} \quad m < -\frac{1}{2} \text{ hoặc } m > \frac{3}{2}. \tag{3}$$

Giả sử $A(x_1; m)$ và $B(x_2; m)$. Ta có:
$$AB = 1 \Leftrightarrow |x_1 - x_2| = 1 \Leftrightarrow (x_1 - x_2)^2 = 1 \Leftrightarrow (x_1 + x_2)^2 - 4x_1 x_2 = 1. \tag{4}$$

Áp dụng định lí Vi-ét cho PT $(2)$ và từ $(4)$ ta có:
$$(2m - 3)^2 - 4(3 - 2m) = 1 \Leftrightarrow m = \frac{1 \pm \sqrt{5}}{2}.$$

**Bài toán tổng quát:** *Cho hàm số $y = f(x)$ và đường thẳng $y = ax + b$ trong đó có phụ thuộc tham số $m$. Tìm $m$ để đường thẳng cắt đồ thị tại 2 điểm $A, B$ sao cho $AB = c$ ($c$ cho trước).*

*Cách giải:* Thực hiện theo các bước (B1, B2...):
- **B1:** Xét PT $f(x) = ax + b$ và biến đổi về một PT bậc 2 (trong chương trình toán THPT chủ yếu gặp loại này).
- **B2:** Tìm điều kiện để PT có 2 nghiệm phân biệt ($\Delta > 0$).
- **B3:** Giả sử các giao điểm là $A(x_1, y_1)$, $B(x_2, y_2)$. Ta có $y_1 = ax_1 + b$, $y_2 = ax_2 + b$. Do đó $AB^2 = (1 + a^2)(x_1 - x_2)^2 = (1 + a^2)[(x_1 + x_2)^2 - 4x_1 x_2]$.
- **B4:** Dùng định lí Vi-ét, tính $x_1 + x_2$, $x_1 x_2$ tìm được $AB^2$ theo $m$.
- **B5:** Giải PT $AB^2 = c^2$ và kết hợp với B2 ta tìm được $m$.

**Bài luyện tập:** *Cho hàm số $y = \dfrac{x^2 - 2x + 3}{x + 1}$. Hãy tìm $m$ để đường thẳng $y = -2x + m$ cắt đồ thị tại 2 điểm $A, B$ sao cho $AB < 2$.*

## Câu II

1) *Giải bất phương trình:*
$$\frac{\sqrt{2(x^2 - 16)}}{\sqrt{x - 3}} + \sqrt{x - 3} > \frac{7 - x}{\sqrt{x - 3}}.$$

2) *Giải hệ phương trình:*
$$\begin{cases} \log_{\frac{1}{4}}(y - x) - \log_4 \dfrac{1}{y} = 1 & (1) \\ x^2 + y^2 = 25 & (2) \end{cases}$$

**Hướng dẫn giải:**

1) Điều kiện $x \ge 4$ $(1)$. Quy đồng mẫu số dẫn đến:
$$\sqrt{2(x^2 - 16)} > 10 - 2x. \tag{2}$$

Với $x > 5$: BPT thỏa mãn vì vế phải âm.

Với $4 \le x \le 5$ $(3)$: Bình phương 2 vế của BPT $(2)$ ta được:
$$x^2 - 20x + 66 < 0 \Leftrightarrow 10 - \sqrt{34} < x < 10 + \sqrt{34}.$$

Kết hợp với điều kiện $(3)$ ta được $10 - \sqrt{34} < x \le 5$.

*Đáp số:* $x > 10 - \sqrt{34}$.

2) Điều kiện $\begin{cases} y - x > 0 \\ y > 0. \end{cases}$

PT $(1) \Leftrightarrow -\log_4(y - x) + \log_4 y = 1 \Leftrightarrow \log_4 \dfrac{y}{y - x} = 1 \Leftrightarrow \dfrac{y}{y - x} = 4$ hay $y = \dfrac{4x}{3}$.

Thay vào PT $(2)$ với $y > 0$ tìm được nghiệm $(x, y) = (3, 4)$.

## Câu III

1) *Trong mặt phẳng với hệ tọa độ $Oxy$ cho hai điểm $A(0; 2)$ và $B(-\sqrt{3}; -1)$. Tìm tọa độ trực tâm và tọa độ tâm đường tròn ngoại tiếp của tam giác $OAB$.*

2) *Trong không gian với hệ tọa độ $Oxyz$ cho hình chóp $SABCD$ có đáy $ABCD$ là hình thoi, $AC$ cắt $BD$ tại gốc tọa độ $O$. Biết $A(2; 0; 0)$, $B(0; 1; 0)$, $S(0; 0; 2\sqrt{2})$. Gọi $M$ là trung điểm của cạnh $SC$.*
   - *a) Tính góc và khoảng cách giữa hai đường thẳng $SA, BM$.*
   - *b) Giả sử mặt phẳng $(ABM)$ cắt đường thẳng $SD$ tại điểm $N$. Tính thể tích khối chóp $SABMN$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/325/figures/dh-khoi-a-hinh-chop-sabcd.svg' | relative_url }}" alt="Hình chóp SABCD trong hệ trục Oxyz — Câu III.2">
  <figcaption>Hình chóp $SABCD$ trong hệ trục tọa độ $Oxyz$</figcaption>
</figure>

**Hướng dẫn giải:**

1) *Cách 1:* Gọi $H(a, b)$ là trực tâm $\triangle OAB$:
$$\begin{cases} OH \perp AB \\ HA \perp OB \end{cases} \Leftrightarrow \begin{cases} \overrightarrow{OH} \cdot \overrightarrow{AB} = 0 \\ \overrightarrow{HA} \cdot \overrightarrow{OB} = 0. \end{cases} \tag{1}$$

Trong đó $\overrightarrow{OH} = (a, b)$; $\overrightarrow{AB} = (-\sqrt{3}; -3)$; $\overrightarrow{HA} = (-a, 2 - b)$; $\overrightarrow{OB} = (-\sqrt{3}, -1)$. Thay vào $(1)$ tính được $H(\sqrt{3}, -1)$.

Giả sử $I(c, d)$ là tâm đường tròn ngoại tiếp $\triangle OAB$. Ta có hệ $\begin{cases} OI^2 = AI^2 \\ AI^2 = BI^2. \end{cases}$ Giải hệ này ta được $I(-\sqrt{3}, 1)$.

*Cách 2:*
- Đường cao $AH$ có PT: $-\sqrt{3}x - (y - 2) = 0$, đường cao $BH$ có PT: $y + 1 = 0 \Rightarrow H(\sqrt{3}, -1)$.
- Đường trung trực $OA$ có PT: $y - 1 = 0$, đường trung trực $OB$ có PT: $\sqrt{3}x + y + 2 = 0 \Rightarrow I(-\sqrt{3}, 1)$.

2) Ta có $A \in Ox$, $B \in Oy$, $S \in Oz$ và $SO$ là đường cao của hình chóp $SABCD$; $SA = SC = 2\sqrt{3}$.

**2a)** Vì $OM \parallel SA$ nên gọi $\varphi$ là góc giữa hai đường thẳng $SA, BM$ thì $\varphi = \widehat{OMB}$.

Do $OB \perp \operatorname{mp}(SAC) \Rightarrow OB \perp OM$, từ tam giác vuông $OBM \Rightarrow \operatorname{tg}\varphi = \dfrac{OB}{OM} = \dfrac{1}{\sqrt{3}} \Rightarrow \varphi = 30^\circ$.

Trong $\operatorname{mp}(SAC)$ dựng $MK \perp SA$. Vì $SA \parallel OM$ nên $MK \perp OM$ $(1)$. Do $OB \perp \operatorname{mp}(SOA)$ nên $OB \perp KM$ $(2)$. Từ $(1), (2)$ suy ra $MK \perp \operatorname{mp}(OBM) \Rightarrow MK \perp MB$. Vậy $MK$ là khoảng cách giữa $SA$ và $BM$. Kẻ $OI \perp SA$ thì $MK = OI$.

Từ tam giác vuông $SOA$ có:
$$OI = \frac{OA \cdot OS}{SA} = \frac{2 \cdot 2\sqrt{2}}{2\sqrt{3}} = \frac{2\sqrt{6}}{3}.$$

Vậy $MK = \dfrac{2\sqrt{6}}{3}$.

**2b)** Nhận thấy $MN \parallel CD \parallel AB$ nên $N$ là trung điểm của $SD$. Ta có:
$$V_{SABD} = V_{SBCD} = \frac{1}{2} V_{SABCD} = \frac{4\sqrt{2}}{3}.$$

Mặt khác $\dfrac{V_{SABN}}{V_{SABD}} = \dfrac{SN}{SD} = \dfrac{1}{2}$; $\dfrac{V_{SBMN}}{V_{SBCD}} = \dfrac{SM}{SC} \cdot \dfrac{SN}{SD} = \dfrac{1}{4}$.

Suy ra $V_{SABN} = \dfrac{2\sqrt{2}}{3}$; $V_{SBMN} = \dfrac{\sqrt{2}}{3}$.

Vậy $V_{SABMN} = \dfrac{2\sqrt{2}}{3} + \dfrac{\sqrt{2}}{3} = \sqrt{2}$ (đvtt).

*Nhận xét:* Để tính khoảng cách $d$ giữa 2 đường thẳng chéo nhau $\Delta_1, \Delta_2$ trong không gian bằng phương pháp tổng hợp ta thực hiện các bước:
- **B1:** Tìm mặt phẳng $(\alpha)$ chứa $\Delta_2$ và song song với $\Delta_1$ thì $d(\Delta_1, \Delta_2) = d(\Delta_1, (\alpha))$.
- **B2:** Tìm trên $(\Delta_1)$ điểm $M$ sao cho xác định được chân đường vuông góc hạ từ $M$ đến $\operatorname{mp}(\alpha)$ thì $d(\Delta_1, \Delta_2) = d(M, \operatorname{mp}(\alpha))$.

**Bài luyện tập:** *Cho hình lập phương $ABCD.A_1B_1C_1D_1$ cạnh $a$. Tính khoảng cách giữa 2 đường thẳng $AC$ và $DC_1$ theo $a$.*

## Câu IV

1) *Tính tích phân $I = \displaystyle\int_1^2 \frac{x}{1 + \sqrt{x - 1}}\,dx$.*

2) *Tìm hệ số của $x^8$ trong khai triển thành đa thức của $[1 + x^2(1 - x)]^8$.*

**Hướng dẫn giải:**

1) Đặt $t = 1 + \sqrt{x - 1}$ ta được $\sqrt{x - 1} = t - 1 \ge 0 \Rightarrow x = t^2 - 2t + 2 \Rightarrow dx = (2t - 2)\,dt$.

Với $x = 1 \Rightarrow t = 1$; $x = 2 \Rightarrow t = 2$. Ta được:
$$I = \int_1^2 \frac{(t^2 - 2t + 2)(2t - 2)}{t}\,dt = \int_1^2 \left(2t^2 - 6t + 8 - \frac{4}{t}\right)dt = \frac{11}{3} - 4\ln 2.$$

**Bài toán tổng quát:** *Tính tích phân dạng $I = \displaystyle\int \frac{P(x)}{\sqrt{ax + b} + c}\,dx$, trong đó $P(x)$ là một đa thức.*

*Cách giải:* Đặt $t = \sqrt{ax + b} + c$. Ta được $\sqrt{ax + b} = t - c \ge 0$, $ax + b = t^2 - 2ct + c^2$; $x = \dfrac{1}{a}(t^2 - 2ct + c^2 - b)$; $dx = \dfrac{1}{a}(2t - 2c)\,dt$. Ta được tích phân của một hàm phân thức mà tử số là một đa thức của $t$ còn mẫu số bằng $t$.

**Bài luyện tập:** *Tìm tích phân $I = \displaystyle\int_0^1 \frac{4x - 3}{2 + \sqrt{3x + 1}}\,dx$.*

2) Gọi đa thức đã cho là $P(x)$. Khi khai triển $P(x)$ ta được một tổng gồm các số hạng có dạng $C_8^n x^{2n}(1 - x)^n$ với $0 \le n \le 8$, $n \in \mathbb{N}$.

Mặt khác với mỗi $n > 0$, khai triển $x^{2n}(1 - x)^n$ ta lại được một tổng gồm các số hạng có dạng $C_n^k x^{2n}(-x)^k = C_n^k(-1)^k x^{2n + k}$.

Vậy khi khai triển $P(x)$ ta được một tổng gồm các số hạng có dạng $C_8^n C_n^k (-1)^k x^{2n + k}$ với $0 \le k \le n \le 8$.

Số hạng chứa $x^8$ ứng với $2n + k = 8 \Rightarrow k = 8 - 2n$ là một số chẵn. Bằng cách thử trực tiếp ta tìm được $k = 0, n = 4$ và $k = 2, n = 3$.

Vậy hệ số của $x^8$ là $C_8^4 C_4^0 + C_8^3 C_3^2 = 238$.

**Bài toán tổng quát:** *Tìm hệ số của $x^m$ khi khai triển $P(x) = (a + bx^p + cx^q)^n$ trong đó $m, p, q$ là các số hữu tỉ, $n$ là số nguyên dương.*

*Cách giải:*
- **B1:** Viết số hạng tổng quát khi khai triển $P(x)$ thành một đa thức theo các lũy thừa của $(bx^p + cx^q)$.
- **B2:** Viết số hạng tổng quát khi khai triển các số hạng dạng $(bx^p + cx^q)^k$ thành một đa thức theo các lũy thừa của $x$.
- **B3:** Từ số hạng tổng quát của hai khai triển trên ta tính được hệ số của số hạng chứa $x^m$.

**Bài luyện tập:**
1. *Tìm số hạng không chứa $x$ khi khai triển $P(x) = \left(1 + 2x - \dfrac{1}{x^2}\right)^9$.*
2. *Tìm hệ số của số hạng chứa $\dfrac{1}{\sqrt[3]{x}}$ khi khai triển $P(x) = \left(1 - 2\sqrt{x} + \dfrac{1}{\sqrt[3]{x^2}}\right)^7$.*

*(Vì khuôn khổ tờ báo mời các bạn xem tiếp các cách giải của câu V trong số báo sau.)*
