---
layout: thtt_article
title: "Tổng quát một bài toán vectơ và ứng dụng"
slug: "06-tong-quat-mot-bai-toan-vecto-va-ung-dung"
section: "Diễn đàn dạy học toán"
author: "Vũ Nguyên Duy (GV THPT chuyên Huỳnh Mẫn Đạt, Kiên Giang)"
issue: 538
month: 4
year: 2022
magazine_pages: "21–24"
pages: "21–24"
lang: vi
permalink: /thtt/538/06-tong-quat-mot-bai-toan-vecto-va-ung-dung/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/photos/sec-dddh.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Theo chương trình và sách giáo khoa mới, việc phát triển năng lực tư duy sáng tạo cho học sinh từ những bài toán gốc rất quan trọng. Xuất phát từ một bài toán cơ bản trong hình học vectơ lớp 10, bài viết này trình bày dạng tổng quát và các ứng dụng giải quyết những bài toán hình học hay.

## Bài toán 1 (Bài toán ban đầu)

Cho tam giác $ABC$ và điểm $M$ trên đoạn $BC$ thỏa mãn $\overrightarrow{MB} = k\overrightarrow{MC}\ (k < 0)$. Chứng minh rằng:
$$\overrightarrow{AM} = \frac{\overrightarrow{AB} - k\overrightarrow{AC}}{1 - k}.$$

*Lời giải.* Áp dụng quy tắc trừ vectơ và chèn điểm $A$:
$$\overrightarrow{MB} = k\overrightarrow{MC} \Leftrightarrow \overrightarrow{AB} - \overrightarrow{AM} = k\left(\overrightarrow{AC} - \overrightarrow{AM}\right) \Leftrightarrow (1 - k)\overrightarrow{AM} = \overrightarrow{AB} - k\overrightarrow{AC} \Rightarrow \overrightarrow{AM} = \frac{\overrightarrow{AB} - k\overrightarrow{AC}}{1 - k}.$$

Khi $M$ thuộc đoạn $BC$ nhưng không cho trước tỉ số $k$, ta biểu diễn $k$ theo tỉ lệ độ dài trên đoạn $BC$ để thu được bài toán tổng quát sau.

## Bài toán 2 (Bài toán tổng quát)

Cho tam giác $ABC$ và điểm $M$ trên đoạn $BC$. Chứng minh rằng:
$$\overrightarrow{AM} = \frac{MC}{BC}\overrightarrow{AB} + \frac{MB}{BC}\overrightarrow{AC}.$$

*Lời giải.* Do $M$ nằm trên đoạn $BC$ nên $\overrightarrow{MB} = -\dfrac{MB}{MC}\overrightarrow{MC}\ (1)$. Chèn điểm $A$:
$$\overrightarrow{AB} - \overrightarrow{AM} = -\frac{MB}{MC}\left(\overrightarrow{AC} - \overrightarrow{AM}\right).$$
Quy đồng và rút gọn ta thu được $\overrightarrow{AM} = \dfrac{MC}{BC}\overrightarrow{AB} + \dfrac{MB}{BC}\overrightarrow{AC}$.

## Ứng dụng bài toán tổng quát

### Bài toán 2.1

Gọi độ dài các cạnh $BC, CA, AB$ của tam giác $ABC$ lần lượt là $a, b, c$; điểm $I$ là tâm đường tròn nội tiếp tam giác $ABC$.

a) Chứng minh rằng $a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0}$.

b) Đường tròn nội tiếp $(I)$ tiếp xúc với các cạnh $BC, CA, AB$ lần lượt tại $D, E, F$. Chứng minh rằng $a\overrightarrow{ID} + b\overrightarrow{IE} + c\overrightarrow{IF} = \vec{0}$.

*Lời giải.*

a) Gọi $A'$ là giao điểm của $AI$ và $BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-06-1.svg' | relative_url }}" alt="Hình vẽ Bài toán 2.1a">
</figure>

Áp dụng Bài toán 2 trong tam giác $IBC$:
$$\overrightarrow{IA'} = \frac{A'C}{BC}\overrightarrow{IB} + \frac{A'B}{BC}\overrightarrow{IC} \quad (*).$$
Theo tính chất đường phân giác, $\dfrac{A'B}{A'C} = \dfrac{AB}{AC} = \dfrac{c}{b}$, suy ra:
$$\frac{A'B}{BC} = \frac{c}{b + c} \quad (1), \qquad \frac{A'C}{BC} = \frac{b}{b + c} \quad (2).$$
Lại áp dụng tính chất phân giác trong tam giác $ABA'$:
$$\frac{IA'}{IA} = \frac{A'B}{AB} = \frac{A'C}{AC} = \frac{A'B + A'C}{AB + AC} = \frac{a}{b + c} \Rightarrow \overrightarrow{IA'} = -\frac{a}{b + c}\overrightarrow{IA} \quad (3).$$
Thay $(1)$, $(2)$, $(3)$ vào $(*)$ ta được $a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0}$.

b) Đặt $AE = AF = x;\ BF = BD = y;\ CD = CE = z$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-06-2.svg' | relative_url }}" alt="Hình vẽ Bài toán 2.1b">
</figure>

Áp dụng Bài toán 2 vào tam giác $IBC$ ta được $\overrightarrow{ID} = \dfrac{DC}{BC}\overrightarrow{IB} + \dfrac{DB}{BC}\overrightarrow{IC}$ hay $a\overrightarrow{ID} = z\overrightarrow{IB} + y\overrightarrow{IC}$. Tương tự:
$$b\overrightarrow{IE} = z\overrightarrow{IA} + x\overrightarrow{IC}, \qquad c\overrightarrow{IF} = y\overrightarrow{IA} + x\overrightarrow{IB}.$$
Cộng vế theo vế:
$$a\overrightarrow{ID} + b\overrightarrow{IE} + c\overrightarrow{IF} = (y + z)\overrightarrow{IA} + (z + x)\overrightarrow{IB} + (x + y)\overrightarrow{IC} = a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0}.$$

### Bài toán 2.2

Cho tam giác $ABC$ và điểm $M$ nằm trong tam giác. Gọi $S_a, S_b, S_c$ lần lượt là diện tích các tam giác $MBC, MCA, MAB$. Chứng minh rằng:
$$S_a\overrightarrow{MA} + S_b\overrightarrow{MB} + S_c\overrightarrow{MC} = \vec{0}.$$

*Lời giải.* Gọi $A'$ là giao điểm của $AM$ và $BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-06-3.svg' | relative_url }}" alt="Hình vẽ Bài toán 2.2">
</figure>

Áp dụng Bài toán 2 trong tam giác $MBC$: $\overrightarrow{MA'} = \dfrac{A'C}{BC}\overrightarrow{MB} + \dfrac{A'B}{BC}\overrightarrow{MC} \quad (*)$.

Chú ý $\dfrac{A'C}{A'B} = \dfrac{S_{MA'C}}{S_{MA'B}} = \dfrac{S_b}{S_c}$, suy ra:
$$\frac{A'C}{BC} = \frac{S_b}{S_b + S_c} \quad (1), \qquad \frac{A'B}{BC} = \frac{S_c}{S_b + S_c} \quad (2).$$
Ngoài ra:
$$\frac{MA'}{MA} = \frac{S_{MA'B}}{S_{MAB}} = \frac{S_{MA'C}}{S_{MAC}} = \frac{S_a}{S_b + S_c} \Rightarrow \overrightarrow{MA'} = -\frac{S_a}{S_b + S_c}\overrightarrow{MA} \quad (3).$$
Thay $(1)$, $(2)$, $(3)$ vào $(*)$ thu được $S_a\overrightarrow{MA} + S_b\overrightarrow{MB} + S_c\overrightarrow{MC} = \vec{0}$.

*Nhận xét.* Khi $M \equiv G$ (trọng tâm) ta có $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} = \vec{0}$; khi $M \equiv I$ (tâm nội tiếp) ta thu lại kết quả Bài toán 2.1a: $a\overrightarrow{IA} + b\overrightarrow{IB} + c\overrightarrow{IC} = \vec{0}$.

### Bài toán 2.3

Cho tam giác $ABC$, đường tròn nội tiếp $(I)$ tiếp xúc với $BC, CA, AB$ lần lượt tại $D, E, F$. Đường thẳng $DI$ cắt $EF$ tại $N$. Chứng minh đường thẳng $AN$ đi qua trung điểm của $BC$.

*Lời giải.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/538/figures/fig-06-4.svg' | relative_url }}" alt="Hình vẽ Bài toán 2.3">
</figure>

Gọi $M$ là trung điểm $BC$ thì $\overrightarrow{AM} = \dfrac{1}{2}\overrightarrow{AB} + \dfrac{1}{2}\overrightarrow{AC} \quad (1)$.

Áp dụng Bài toán 2 trong tam giác $AEF$:
$$\overrightarrow{AN} = \frac{NE}{FE}\overrightarrow{AF} + \frac{NF}{FE}\overrightarrow{AE} = \frac{NE}{FE}\cdot\frac{AF}{AB}\overrightarrow{AB} + \frac{NF}{FE}\cdot\frac{AE}{AC}\overrightarrow{AC} \quad (2).$$
Gọi $L$ là giao điểm của $AI$ với $BC$. Ta có $\widehat{FIN} = \widehat{FBD}$ (cùng bù với $\widehat{FID}$) hay $\widehat{FIN} = \widehat{ABL}$, và $\widehat{NFI} = \widehat{BAL}$ (góc có cạnh tương ứng vuông góc), suy ra $\triangle FIN \sim \triangle ABL$. Tương tự $\triangle EIN \sim \triangle ACL$.

Do đó $\dfrac{NF}{LA} = \dfrac{FI}{AB}$ và $\dfrac{NE}{LA} = \dfrac{EI}{AC}$, suy ra $\dfrac{NF}{NE} = \dfrac{AC}{AB}$ hay $\dfrac{NE}{AB} = \dfrac{NF}{AC}$. Vì $AE = AF$ nên:
$$\frac{NE}{FE}\cdot\frac{AF}{AB} = \frac{NF}{FE}\cdot\frac{AE}{AC} = k \quad (3).$$
Từ $(1)$, $(2)$, $(3)$ suy ra $\overrightarrow{AM} = \dfrac{1}{2k}\overrightarrow{AN}$. Vậy $A, M, N$ thẳng hàng, tức đường thẳng $AN$ đi qua trung điểm $M$ của $BC$.

## Tài liệu tham khảo

1. Tạp chí Toán học và Tuổi trẻ, Nhà xuất bản Giáo dục Việt Nam.
2. Tài liệu giáo khoa chuyên toán Hình học 10, Nhà xuất bản Giáo dục Việt Nam.
