---
layout: thtt_article
title: "Mối liên hệ giữa ba tam giác nội tiếp nhau"
slug: "13-moi-lien-he-giua-ba-tam-giac-noi-tiep-nhau"
section: "Tìm hiểu sâu thêm toán học sơ cấp"
author: "Hồ Quang Vinh (GV Khoa Toán ĐHSP Vinh)"
issue: 270
month: "12"
year: 1999
magazine_pages: "14–15"
pages: "14–15"
lang: vi
permalink: /thtt/270/13-moi-lien-he-giua-ba-tam-giac-noi-tiep-nhau/
---

Trong bài báo này chúng tôi xin giới thiệu với các bạn một số tính chất của ba tam giác nội tiếp nhau.

Cho tam giác $ABC$ "nội tiếp trong tam giác" $A_2B_2C_2$ (nghĩa là $A \in B_2C_2$; $B \in C_2A_2$; $C \in A_2B_2$) và "ngoại tiếp tam giác" $A_1B_1C_1$ (nghĩa là $A_1 \in BC$; $B_1 \in CA$; $C_1 \in AB$) sao cho:
$$A_2B_2 \parallel A_1B_1, \quad B_2C_2 \parallel B_1C_1 \quad \text{và} \quad C_2A_2 \parallel C_1A_1 \qquad (*) \quad (\text{Hình 1}).$$

Ta kí hiệu $a, b, c; p, r, R, S, a_i, b_i, c_i, p_i, r_i, R_i, S_i$ tương ứng là ba cạnh, nửa chu vi, bán kính đường tròn nội tiếp, bán kính đường tròn ngoại tiếp, diện tích của $\Delta ABC$ và $\Delta A_iB_iC_i$ ($i = 1, 2$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/270/figures/fig-13-1.svg' | relative_url }}" alt="Hình 1: Ba tam giác nội tiếp nhau A1B1C1, ABC, A2B2C2">
  <figcaption>Hình 1</figcaption>
</figure>

Nhà toán học Pháp J. Peletier (Pêlơchiê) (1517–1752) khi nghiên cứu quyển *Cơ sở* của Ơclit đã tìm ra tính chất sau của ba tam giác nội tiếp nhau.

**Định lí Peletier.** Với giả thiết $(*)$, diện tích tam giác $ABC$ bằng trung bình nhân của diện tích hai tam giác $A_1B_1C_1$ và $A_2B_2C_2$, nghĩa là:
$$S^2 = S_1 \cdot S_2. \qquad (1)$$

**Chứng minh.** Vì $\Delta A_1B_1C_1 \sim \Delta A_2B_2C_2$ (Hình 1) nên $\dfrac{c_1}{c_2} = \dfrac{h_1}{h_2}$. Từ đó:
$$S_1 \cdot S_2 = \frac{1}{4}(c_1 \cdot h_2)^2, \qquad (2)$$
trong đó $h_i$ là đường cao của $\Delta A_iB_iC_i$ xuất phát từ đỉnh $C_i$ ($i = 1, 2$).

Mặt khác:
$$S = S_{AB_1C_1} + S_{BA_1C_1} + S_{CA_1B_1} + S_{A_1B_1C_1}.$$
Do $S_{AB_1C_1} = S_{C_2B_1C_1}$, $S_{BA_1C_1} = S_{C_2A_1C_1}$ và $S_{C_2A_1B_1} = S_{C_2B_1C_1} + S_{C_2A_1C_1} + S_{A_1B_1C_1}$, suy ra:
$$S = S_{CA_1B_1} + S_{C_2A_1B_1} = \frac{1}{2} c_1 \cdot (h' + h''),$$
trong đó $h'$ và $h''$ tương ứng là các khoảng cách từ $C$ và $C_2$ đến $A_1B_1$, mà $h' + h'' = h_2$ nên:
$$S = \frac{1}{2} c_1 \cdot h_2. \qquad (3)$$
Từ $(2)$ và $(3)$ ta có công thức $(1)$.

Sau đây chúng ta sẽ sử dụng định lí trên để giải quyết các bài toán hệ thức lượng trong tam giác.

## Bài toán 1

Giả sử đường tròn nội tiếp $\Delta ABC$ tiếp xúc với các cạnh $BC, CA$ và $AB$ lần lượt tại $A_1, B_1, C_1$. Các đường thẳng qua các điểm $A, B, C$ theo thứ tự song song với $B_1C_1, C_1A_1, A_1B_1$ cắt nhau tạo thành tam giác $A_2B_2C_2$. Chứng minh rằng:  
a) $S_2 = \dfrac{abc}{2r}$;  
b) $R_2 = 2R$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/270/figures/fig-13-2.svg' | relative_url }}" alt="Hình 2: Đường tròn nội tiếp ABC và tam giác A2B2C2">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.** Gọi $Q$ là tâm đường tròn nội tiếp tam giác $ABC$ (Hình 2).

a) Ta có:
$$S_1 = S_{QB_1C_1} + S_{QC_1A_1} + S_{QA_1B_1} = \frac{1}{2} r^2 (\sin A + \sin B + \sin C).$$
Áp dụng định lí hàm số sin ta được:
$$S_1 = \frac{1}{2} r^2 \cdot \frac{a + b + c}{2R} = \frac{pr^2}{2R} = \frac{Sr}{2R}.$$
Áp dụng định lí Peletier ta có:
$$S_2 = \frac{S^2}{S_1} = \frac{2R}{r} \cdot S = \frac{2R}{r} \cdot \frac{abc}{4R} = \frac{abc}{2r} \quad (\text{đpcm}).$$

b) Ta có $\Delta A_1B_1C_1 \sim \Delta A_2B_2C_2 \Rightarrow \dfrac{a_1}{a_2} = \sqrt{\dfrac{S_1}{S_2}} = k$ ($k$ là tỉ số đồng dạng).  
Từ câu (a) $\Rightarrow k = \dfrac{r}{2R}$.  
Mặt khác: $R_2 = \dfrac{R_1}{k} = \dfrac{2RR_1}{r}$, mà $R_1 = r \Rightarrow R_2 = 2R$ (đpcm).

## Bài toán 2

Cho tam giác $ABC$ có $3$ góc nhọn với các đường cao $AA_1, BB_1, CC_1$. Các đường thẳng qua các điểm $A, B, C$ theo thứ tự song song với $B_1C_1, C_1A_1, A_1B_1$ cắt nhau tạo thành tam giác $A_2B_2C_2$. Tính theo các yếu tố của $\Delta ABC$:  
a) bán kính đường tròn nội tiếp $\Delta A_1B_1C_1$;  
b) bán kính $R_2$ của đường tròn ngoại tiếp $\Delta A_2B_2C_2$;  
c) nửa chu vi $p_2$ của $\Delta A_2B_2C_2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/270/figures/fig-13-3.svg' | relative_url }}" alt="Hình 3: Tam giác nhọn ABC với các đường cao và tam giác A2B2C2">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** (Hình 3)

a) Dễ chứng minh được tâm đường tròn ngoại tiếp $\Delta ABC$ chính là tâm đường tròn nội tiếp $\Delta A_2B_2C_2$ ($r_2 = R$). Vì $\Delta AB_1C_1 \sim \Delta ABC$ nên $\dfrac{a_1}{a} = \dfrac{AC_1}{AC} = \cos A \Rightarrow a_1 = a\cos A$. Tương tự: $b_1 = b\cos B$, $c_1 = c\cos C$; ta có $\widehat{A_1} = 180^\circ - 2\widehat{A}$, $\widehat{B_1} = 180^\circ - 2\widehat{B}$, $\widehat{C_1} = 180^\circ - 2\widehat{C}$.

Suy ra:
$$S_1 = \frac{1}{2} b_1 \cdot c_1 \cdot \sin A_1 = \frac{1}{2} bc \sin 2A \cdot \cos B \cdot \cos C = (bc \sin A) \cos A \cos B \cos C = 2S \cos A \cos B \cos C.$$
Áp dụng định lí Peletier:
$$S_2 = \frac{S^2}{S_1} = \frac{S}{2\cos A \cos B \cos C}.$$
Từ đó ta tìm được tỉ số đồng dạng của $2$ tam giác $A_1B_1C_1$ và $A_2B_2C_2$ là:
$$k = \sqrt{\frac{S_1}{S_2}} = 2|\cos A \cos B \cos C| = 2\cos A \cos B \cos C \quad (\text{do } \Delta ABC \text{ nhọn}).$$
Do đó $r_1 = k \cdot r_2 = 2 r_2 \cos A \cos B \cos C$, mà $r_2 = R \Rightarrow r_1 = 2R \cos A \cos B \cos C$.

b) Áp dụng định lí hàm số sin cho $\Delta A_1B_1C_1$ rồi $\Delta ABC$ ta nhận được:
$$2R_1 = \frac{a_1}{\sin A_1} = \frac{a\cos A}{\sin(180^\circ - 2A)} = \frac{a}{2\sin A} = R.$$
Mặt khác: $\dfrac{R_1}{R_2} = k = 2\cos A \cos B \cos C \Rightarrow R_2 = \dfrac{R}{4\cos A \cos B \cos C}$.

c) Ta có:
$$\begin{aligned}
p_1 &= \frac{1}{2}(a_1 + b_1 + c_1) = \frac{1}{2}(a\cos A + b\cos B + c\cos C) \\
&= R(\sin A \cos A + \sin B \cos B + \sin C \cos C) \\
&= \frac{R}{2}(\sin 2A + \sin 2B) - R\sin C \cdot \cos(A + B) = 2R\sin A \sin B \sin C.
\end{aligned}$$
Do $\dfrac{p_1}{p_2} = k = 2\cos A \cos B \cos C \Rightarrow p_2 = R \cdot \tan A \tan B \tan C$.

## Bài toán 3

Cho tam giác $ABC$. $M$ là một điểm nằm trong tam giác. $AM, BM, CM$ theo thứ tự cắt $BC, CA, AB$ tại $A_1, B_1, C_1$. Các đường thẳng qua các điểm $A, B, C$ theo thứ tự song song với $B_1C_1, C_1A_1, A_1B_1$ cắt nhau tạo thành tam giác $A_2B_2C_2$. Chứng minh rằng: $S_2 \ge 4S$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/270/figures/fig-13-4.svg' | relative_url }}" alt="Hình 4: Điểm M trong tam giác ABC và tam giác A2B2C2">
  <figcaption>Hình 4</figcaption>
</figure>

**Lời giải.** (Hình 4) Theo định lí Peletier:
$$S_1 \cdot S_2 = S^2. \qquad (1)$$
Mặt khác không khó khăn chứng minh được:
$$S_1 \le \frac{1}{4} S. \qquad (2)$$
Từ $(1)$ và $(2)$ suy ra $S_2 \ge 4S$. Đẳng thức xảy ra $\iff S_1 = \dfrac{1}{4} S \iff M$ là trọng tâm $\Delta ABC$.

## Bài toán 4 *(Mời bạn đọc giải)*

Cho $\Delta ABC$. $A_1, B_1, C_1$ lần lượt nằm trên $BC, CA, AB$ sao cho $\dfrac{AC_1}{BC_1} = \alpha$; $\dfrac{BA_1}{CA_1} = \beta$; $\dfrac{CB_1}{AB_1} = \gamma$. Các đường thẳng qua các điểm $A, B, C$ theo thứ tự song song với $B_1C_1, C_1A_1, A_1B_1$ cắt nhau tạo thành $\Delta A_2B_2C_2$. Tính $k = \dfrac{a_1}{a_2}$ theo $\alpha, \beta, \gamma$ và $S$.

Chúc các bạn thành công!

---

## Đính chính

- Bài **T3/269 (11/1999)** trong Đề ra kì này đã in thiếu một câu. Xin sửa lại như sau:  
  **T3/269.** Tìm giá trị nhỏ nhất của biểu thức $B = (1 + x)\left(1 + \dfrac{1}{y}\right) + (1 + y)\left(1 + \dfrac{1}{x}\right)$ trong đó $x, y$ là các số dương thỏa mãn $x^2 + y^2 = 1$.
- Trong bài của tác giả Mai Thắng (trang 20 số 255 — 9/1998) in thiếu một biểu thức của bài toán 3, xin sửa lại là: *"Giải và biện luận theo tham số $m$ bất phương trình: $|\cot^2 x - \cot x| < |\cot^2 x - m| + |\cot x - m|$"*. Từ việc in thiếu này dẫn đến thắc mắc của bạn đọc và trong mục trả lời bạn đọc số 267 (9/1999) đã nhận định nhầm về nội dung lời giải của tác giả.

Xin đính chính lại và thành thật xin lỗi các tác giả cùng bạn đọc. — *THVTT*
