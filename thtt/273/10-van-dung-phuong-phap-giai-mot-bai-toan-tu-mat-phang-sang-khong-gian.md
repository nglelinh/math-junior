---
layout: thtt_article
title: "Vận dụng phương pháp giải một bài toán từ mặt phẳng sang không gian"
slug: "10-van-dung-phuong-phap-giai-mot-bai-toan-tu-mat-phang-sang-khong-gian"
section: "Diễn đàn dạy và học toán"
author: "Đào Tam (GV Khoa Toán, ĐHSP Vinh)"
issue: 273
month: "03"
year: 2000
magazine_pages: "10–11"
pages: "10–11"
lang: vi
permalink: /thtt/273/10-van-dung-phuong-phap-giai-mot-bai-toan-tu-mat-phang-sang-khong-gian/
---

Các bạn học sinh đã biết nhiều cách giải bài toán sau:

> *Trong $\triangle ABC$ với các đường cao $AA_1, BB_1, CC_1$ đồng quy ở $H$; trung điểm các cạnh $BC, CA, AB$ lần lượt là $M, N, P$; trung điểm các đoạn $HA, HB, HC$ lần lượt là $I, J, K$ thì $9$ điểm $A_1, B_1, C_1, M, N, P, I, J, K$ nằm trên cùng một đường tròn (đường tròn Ơle).*

Dưới đây trình bày một cách giải:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/273/figures/fig-10-duong-tron-ole.svg' | relative_url }}" alt="Đường tròn Ơle chín điểm của tam giác ABC">
  <figcaption>Đường tròn chín điểm (đường tròn Ơle) là ảnh của đường tròn $(O)$ qua phép vị tự $V_H^{1/2}$.</figcaption>
</figure>

Từ giả thiết suy ra $\overrightarrow{HA} = 2\overrightarrow{HI}$, $\overrightarrow{HB} = 2\overrightarrow{HJ}$, $\overrightarrow{HC} = 2\overrightarrow{HK}$ $(1)$.

Gọi $M_1$ là ảnh đối xứng của $H$ qua tâm $M$, khi đó $HBM_1C$ là hình bình hành và $\angle BM_1C + \angle BAC = \angle BHC + \angle BAC = \angle C_1HB_1 + \angle BAC = 180^\circ$. Vậy $ABM_1C$ là tứ giác nội tiếp, suy ra $M_1$ thuộc đường tròn $(O)$ ngoại tiếp $\triangle ABC$. Từ đó $\overrightarrow{HM_1} = 2\overrightarrow{HM}$ $(2)$.

Gọi $A_2$ là ảnh đối xứng của $H$ qua trục $BC$, lập luận tương tự có $A_2$ thuộc $(O)$. Từ đó $\overrightarrow{HA_2} = 2\overrightarrow{HA_1}$ $(3)$.

Từ $(1), (2), (3)$ rút ra rằng $I, J, K, M, A_1$ tương ứng là ảnh của $A, B, C, M_1, A_2$ qua phép vị tự $V_H^{1/2}$ tâm $H$ tỉ số $\dfrac{1}{2}$. Chứng minh tương tự, các điểm $N, P, B_1, C_1$ là ảnh của các điểm $N_1, P_1, B_2, C_2$ thuộc $(O)$ qua $V_H^{1/2}$.

Vậy đường tròn đi qua chín điểm nói trên là ảnh của đường tròn $(O)$ qua phép vị tự $V_H^{1/2}$.

Từ cách giải bài toán trên mặt phẳng có thể đề xuất bài toán mới tương tự trong không gian như sau:

> *Cho tứ diện $ABCD$ có các đường cao $AA_1, BB_1, CC_1, DD_1$ đồng quy tại $H$, bốn trọng tâm $M, N, P, Q$ của bốn mặt tương ứng đối diện với các đỉnh $A, B, C, D$ và bốn điểm $I, J, K, F$ thuộc các đoạn thẳng $HA, HB, HC, HD$ sao cho*
> $$\frac{HI}{HA} = \frac{HJ}{HB} = \frac{HK}{HC} = \frac{HF}{HD} = \frac{1}{3}$$
> *thì $12$ điểm $A_1, B_1, C_1, D_1, M, N, P, Q, I, J, K, F$ thuộc một mặt cầu (Mặt cầu mười hai điểm).*

Bài toán mới đặt ra chỉ đúng cho lớp các *tứ diện trực tâm* tức là tứ diện có các đường cao đồng quy. Các bạn có thể dự đoán bài toán sẽ được giải nhờ sử dụng phép vị tự $V_H^{1/3}$.

Để chứng minh chúng ta cần có bổ đề sau:

**Bổ đề.** *"Trong một tứ diện trực tâm $ABCD$ thì trực tâm $H$, trọng tâm $G$ và tâm $O$ của mặt cầu ngoại tiếp thẳng hàng và $G$ là trung điểm của đoạn $OH$."*

Để chứng minh bổ đề chúng ta sử dụng bài toán quen biết trong hình học phẳng: *"Trong một tam giác thì trọng tâm, trực tâm và tâm đường tròn ngoại tiếp thuộc một đường thẳng"*. Chú ý rằng hình chiếu vuông góc của các điểm $G, O, H$ lên hai mặt phẳng $(BCD)$ và $(ACD)$ tương ứng theo các phương $AA_1$ và $BB_1$ thẳng hàng. Từ đó dẫn tới $G, O, H$ thuộc giao tuyến của hai mặt phẳng cắt nhau.

## Chứng minh bài toán về mặt cầu mười hai điểm

Giả sử $S$ là điểm đối xứng của $A$ qua tâm $O$ của mặt cầu $(O)$ ngoại tiếp tứ diện $ABCD$; $H$ là trực tâm và $G$ là trọng tâm của tứ diện đó. Gọi $E$ là điểm sao cho $\overrightarrow{HE} = 3\overrightarrow{HA_1}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/273/figures/fig-10-mat-cau-12-diem.svg' | relative_url }}" alt="Mặt cầu 12 điểm của tứ diện trực tâm ABCD">
  <figcaption>Mặt cầu mười hai điểm của tứ diện trực tâm $ABCD$ là ảnh của mặt cầu ngoại tiếp $(O)$ qua phép vị tự $V_H^{1/3}$.</figcaption>
</figure>

Trước hết ta chứng minh $\overrightarrow{HM} = \dfrac{1}{3}\overrightarrow{HS}$ $(4)$.

Thật vậy theo mệnh đề nêu trên $G, M$ thuộc mặt phẳng $(HAO)$ và:
$$\begin{aligned}
\overrightarrow{HM} &= \overrightarrow{HG} + \overrightarrow{GM} = \frac{1}{2}\overrightarrow{HO} + \frac{1}{3}\overrightarrow{AG} \\
&= \frac{1}{2}\overrightarrow{HO} + \frac{1}{3}(\overrightarrow{AO} + \overrightarrow{OG}) = \frac{1}{2}\overrightarrow{HO} + \frac{1}{3}\overrightarrow{AO} - \frac{1}{3}\overrightarrow{GO} \\
&= \frac{1}{2}\overrightarrow{HO} + \frac{1}{3}\overrightarrow{AO} - \frac{1}{6}\overrightarrow{HO} = \frac{1}{3}(\overrightarrow{HO} + \overrightarrow{AO}) \\
&= \frac{1}{3}(\overrightarrow{HO} + \overrightarrow{OS}) = \frac{1}{3}\overrightarrow{HS}.
\end{aligned}$$

Từ hệ thức $(4)$ và $\overrightarrow{HA_1} = \dfrac{1}{3}\overrightarrow{HE}$ suy ra $A_1M \parallel ES$ và từ đó $\angle AES = 90^\circ$, hay $E$ thuộc mặt cầu $(O)$.

Các đẳng thức
$$\overrightarrow{HI} = \frac{1}{3}\overrightarrow{HA}; \quad \overrightarrow{HM} = \frac{1}{3}\overrightarrow{HS}; \quad \overrightarrow{HA_1} = \frac{1}{3}\overrightarrow{HE}$$
chứng tỏ rằng các điểm $I, A_1, M$ là ảnh của các điểm $A, E, S$ thuộc mặt cầu $(O)$ qua phép vị tự $V_H^{1/3}$.

Lập luận tương tự đối với ba mặt còn lại của tứ diện $ABCD$ ta thấy các điểm $J, K, F, N, P, Q, B_1, C_1, D_1$ là ảnh của các điểm thuộc mặt cầu $(O)$ qua phép vị tự $V_H^{1/3}$.

Từ đó suy ra mặt cầu đi qua mười hai điểm nói trên là ảnh của mặt cầu $(O)$ ngoại tiếp tứ diện $ABCD$ qua phép vị tự $V_H^{1/3}$.

Từ bài toán về đường tròn Ơle đối với tam giác, các bạn hãy đề xuất và chứng minh bài toán tương tự về mặt cầu $12$ điểm đối với hình tứ diện gần đều (tức là tứ diện có các cạnh đối diện bằng nhau từng đôi một).

## Đính chính (THTT số 272 — 2/2000)

Trong số 272 THTT (2/2000) có một số lỗi, xin sửa lại như sau:
- Trang 2, dòng 6 $\downarrow$: In là $x + y + z \ge 3\sqrt{xyz}$; Sửa là $x + y + z \ge 3\sqrt[3]{xyz}$.
- Trang 10, dòng 19 $\downarrow$: In là $\dfrac{1}{2}[(x_1 - x_2)^2 + (x_2 - x_3)^2] + 3(x_1 x_2 + x_2 x + x_3 x_1)$; Sửa là $\dfrac{1}{2}[(x_1 - x_2)^2 + (x_2 - x_3)^2 + (x_3 - x_1)^2] + 3(x_1 x_2 + x_2 x_3 + x_3 x_1)$.
- Trang 10: In là $\operatorname{Min}(x_1)$; Sửa là $\operatorname{Min}(x_i) \; \forall i$.
- Trang 11: In là $\operatorname{Max}(x_1)$; Sửa là $\operatorname{Max}(x_i) \; \forall i$.
- Bìa 3: ở 2 vòng tròn dưới, in là $A(53), B(36)$; Sửa là $C(56), D(59)$.

*Thành thật xin lỗi tác giả và bạn đọc. — THTT*
