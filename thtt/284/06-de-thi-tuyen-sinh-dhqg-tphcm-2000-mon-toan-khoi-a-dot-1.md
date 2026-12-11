---
layout: thtt_article
title: "Đề thi tuyển sinh Đại học Quốc gia Tp. Hồ Chí Minh năm 2000 môn Toán khối A Đợt I"
slug: "06-de-thi-tuyen-sinh-dhqg-tphcm-2000-mon-toan-khoi-a-dot-1"
section: "Các kì thi toán"
author: "L.T.N"
issue: 284
month: "02"
year: 2001
magazine_pages: "6–7"
pages: "6–7"
lang: vi
permalink: /thtt/284/06-de-thi-tuyen-sinh-dhqg-tphcm-2000-mon-toan-khoi-a-dot-1/
---

## Đề thi

### A. Phần bắt buộc

**Câu I.** Cho hàm số $y = \dfrac{x^2 - x + 1}{x - 1}$.
1) Khảo sát sự biến thiên và vẽ đồ thị hàm số.
2) Tìm tất cả những điểm $M$ trên đồ thị sao cho tổng các khoảng cách từ $M$ đến hai đường tiệm cận là nhỏ nhất.

**Câu II.** Cho $f(x) = (m - 1)\cdot 6^x - \dfrac{2}{6^x} + 2m + 1$.
1) Giải bất phương trình $f(x) \ge 0$ với $m = \dfrac{2}{3}$.
2) Tìm $m$ để $(x - 6^{1-x})f(x) \ge 0$ với mọi $x \in [0, 1]$.

**Câu III.**
1) Tính tích phân $I = \int_{0}^{\pi/4} \sin^4 x\,dx$.
2) Tính tích phân $J = \int_{0}^{1} e^x \sin^2(\pi x)\,dx$.

**Câu IV.**
1) Có bao nhiêu số chẵn gồm $6$ chữ số khác nhau đôi một trong đó chữ số đầu tiên là chữ số lẻ?
2) Có bao nhiêu số gồm $6$ chữ số khác nhau đôi một trong đó có đúng $3$ chữ số lẻ và $3$ chữ số chẵn (chữ số đầu tiên phải khác $0$)?

### B. Phần tự chọn *(Thí sinh được chọn một trong hai câu: Va hoặc Vb)*

**Câu Va.** Trong không gian với hệ trục tọa độ $Oxyz$ cho điểm $I(1, 1, 1)$ và đường thẳng $(D)$ có phương trình:
$$(D): \begin{cases} x - 2y + z - 9 = 0 \\ 2y + z + 5 = 0. \end{cases}$$
1) Xác định tọa độ hình chiếu vuông góc $H$ của $I$ lên đường thẳng $(D)$.
2) Viết phương trình mặt cầu $(C)$ có tâm tại $I$ và cắt đường thẳng $(D)$ tại hai điểm $A, B$ sao cho $AB = 16$.

**Câu Vb.** Cho hình chóp tứ giác $SABCD$ có đáy là hình thang $ABCD$ vuông tại $A$ và $D$, $AB = AD = a$, $CD = 2a$. Cạnh bên $SD$ vuông góc với mặt phẳng $(ABCD)$, $SD = a$.
1) Chứng minh rằng tam giác $SBC$ vuông. Tính diện tích tam giác $SBC$.
2) Tính khoảng cách từ điểm $A$ đến mặt phẳng $(SBC)$.

---

## Hướng dẫn giải

**Câu I.**
1) Bạn đọc tự giải.

2) Đồ thị có hai tiệm cận: $x = 1$ và $y = x$. Gọi $N(x_0; y_0)$ là điểm thuộc đồ thị thì $y_0 = f(x_0) = x_0 + \dfrac{1}{x_0 - 1}$. Khoảng cách từ $N$ tới đường $y = x$ là $\dfrac{|x_0 - y_0|}{\sqrt{2}}$. Do đó tổng hai khoảng cách là:
$$D = |x_0 - 1| + \frac{|x_0 - y_0|}{\sqrt{2}} = |x_0 - 1| + \frac{1}{\sqrt{2}\,|x_0 - 1|}.$$

Áp dụng bất đẳng thức Côsi ta có $D \ge 2\sqrt[4]{\dfrac{1}{2}} = \sqrt[4]{8}$. Đẳng thức xảy ra $\iff |x_0 - 1| = \dfrac{1}{\sqrt{2}\,|x_0 - 1|} \iff x_0 = 1 \pm \sqrt[4]{\dfrac{1}{2}}$.

Từ đó tìm được $2$ điểm:
$$N_1\!\left(1 + \frac{\sqrt[4]{8}}{2};\; 1 + \frac{\sqrt[4]{8}}{2} + \sqrt[4]{2}\right) \quad \text{và} \quad N_2\!\left(1 - \frac{\sqrt[4]{8}}{2};\; 1 - \frac{\sqrt[4]{8}}{2} - \sqrt[4]{2}\right).$$
Khi đó $D$ nhỏ nhất là $\sqrt[4]{8}$.

**Câu II.**
1) Đặt $t = 6^x > 0$ ta có $t^2 - 7t + 6 \le 0 \iff 1 \le t \le 6 \iff 1 \le 6^x \le 6 \iff 0 \le x \le 1$.

2) Với $x = 1$ thì bất phương trình thỏa mãn không phụ thuộc $m$, nên chỉ cần tìm $m$ để bất phương trình thỏa mãn với mọi $x \in [0; 1)$.

Lưu ý $h(x) = x - 6^{1-x} = x - 6\left(\dfrac{1}{6}\right)^x$ là hàm số đồng biến trên $[0; 1)$ và $h(1) = 0$ nên $h(x) < 0$ với $x \in [0; 1)$. Do đó chỉ cần tìm $m$ sao cho $f(x) \le 0$ với $x \in [0; 1)$. Đặt $t = 6^x \in [1; 6)$ ta có:
$$m \le \frac{t^2 - t + 2}{t^2 + 2t} = g(t) \quad \text{với } t \in [1; 6).$$
Lập bảng biến thiên $g(t)$ trên $[1; 6]$ ta có kết quả $m \le \dfrac{1}{2}$.

**Câu III.**
1) Liên tiếp dùng công thức hạ bậc, dễ dàng có $I = \dfrac{3\pi - 8}{32}$.

2) Ta có $J = \dfrac{1}{2}\int_{0}^{1} e^x\,dx - \dfrac{1}{2}\int_{0}^{1} e^x \cos(2\pi x)\,dx$.

Dùng tích phân từng phần cho $J_1 = \int_{0}^{1} e^x \cos(2\pi x)\,dx$ ta có $J_1 = e - 1 + 2\pi J_2$ với $J_2 = \int_{0}^{1} e^x \sin(2\pi x)\,dx$. Mặt khác $J_2 = -2\pi J_1$ nên $J_1 = \dfrac{e - 1}{1 + 4\pi^2}$. Từ đó:
$$J = \frac{2\pi^2(e - 1)}{1 + 4\pi^2}.$$

**Câu IV.**
1) Gọi số thỏa mãn bài toán là $\overline{a_1 a_2 a_3 a_4 a_5 a_6}$ thì $a_1$ là chữ số lẻ và $a_6$ là chữ số chẵn. Do đó $a_1$ có $5$ cách chọn, $a_6$ có $5$ cách chọn và $\overline{a_2 a_3 a_4 a_5}$ có $A_8^4$ cách chọn. Vậy số các số thỏa mãn là $5^2 \cdot A_8^4 = 42\,000$.

2) Có $C_5^3$ cách chọn $3$ chữ số chẵn và $C_5^3$ cách chọn $3$ chữ số lẻ. Nếu cho phép $a_1 = 0$ thì có $C_5^3 \cdot C_5^3 \cdot 6! = 72\,000$ số. Trong số đó, các số có $a_1 = 0$ là $C_4^2 \cdot C_5^3 \cdot 5! = 7\,200$. Vậy số các số thỏa mãn bài toán là $72\,000 - 7\,200 = 64\,800$ số.

**Câu Va.**
1) Đặt $y = k$ thì phương trình tham số của $(D)$ là:
$$\begin{cases} x = 14 + 4k \\ y = k \\ z = -5 - 2k. \end{cases}$$

Vì $H \in (D)$ nên $H(14 + 4k;\; k;\; -5 - 2k) \implies \overrightarrow{IH} = (13 + 4k;\; k - 1;\; -6 - 2k)$. Vectơ chỉ phương của $(D)$ là $\vec{u} = (4;\; 1;\; -2)$.

Ta có $IH \perp (D) \iff \overrightarrow{IH} \cdot \vec{u} = 0 \iff 4(13 + 4k) + (k - 1) - 2(-6 - 2k) = 0 \iff k = -3$. Vậy $H(2;\; -3;\; 1)$.

2) Tam giác $IAB$ cân đỉnh $I$ nên $H$ là trung điểm của $AB$. Từ đó tính được bán kính $R = IA = \sqrt{IH^2 + (AB/2)^2} = 9$ và phương trình mặt cầu là:
$$(x - 1)^2 + (y - 1)^2 + (z - 1)^2 = 81.$$

**Câu Vb.**
1) Gọi $H$ là hình chiếu vuông góc của $B$ trên $DC$ thì tứ giác $ABHD$ là hình vuông, nên $DH = BH = HC = a$, do đó $BC \perp BD$. Mặt khác $SD \perp (ABCD)$ nên $BC \perp SB$. Do đó $\triangle SBC$ là tam giác vuông đỉnh $B$. Diện tích $\triangle SBC$ là $\dfrac{1}{2} SB \cdot BC = \dfrac{1}{2} a^2 \sqrt{6}$.

2) Gọi $K$ là giao điểm của $AH$ và $BD$ thì $K$ là trung điểm của $DB$. Vì $AK \perp BD$ và $BC \perp BD$ nên $AK \parallel BC$. Do đó $d[A; (SBC)] = d[K; (SBC)] = d[D; (SBC)]$. Gọi $I$ là hình chiếu vuông góc của $D$ trên $SB$ thì $DI \perp BC \implies DI \perp (SBC) \implies d[A; (SBC)] = d[D; (SBC)] = DI = \dfrac{a\sqrt{6}}{3}$.

---

### Câu lạc bộ THTT — Cuộc chơi đầu thiên niên kỉ mới: Đoán tuổi và biết ai qua ảnh

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/284/photos/photo-doan-tuoi-284.webp' | relative_url }}" alt="Ảnh chân dung cuộc chơi Đoán tuổi và biết ai qua ảnh số 284">
  <figcaption>Người trong ảnh là ai và ảnh chụp khi bao nhiêu tuổi? (Gợi ý: Người trong ảnh đã từng có ảnh khác in trên THTT)</figcaption>
</figure>
