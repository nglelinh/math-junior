---
layout: thtt_article
title: "Nhiều cách giải cho một bài toán — Bài toán 14 & Bài toán 16"
slug: 15-nhieu-cach-giai-cho-mot-bai-toan
section: "Nhiều cách giải cho một bài toán"
author: "Nguyễn Anh Vũ, Lê Mai, Đậu Công Nho"
issue: 493
month: "07"
year: 2018
magazine_pages: "44–45"
pages: [46, 47]
lang: vi
permalink: /thtt/493/15-nhieu-cach-giai-cho-mot-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/photos/header-nhieu-cach-giai.webp' | relative_url }}" alt="Chuyên mục Nhiều cách giải cho một bài toán">
</figure>

## Bài toán 14
*Cho hình chóp $S.ABCD$, đáy $ABCD$ là hình thang ($AD \parallel BC$) và $AD = 2BC$. Gọi $M, N$ lần lượt là trung điểm của $SA$ và $SB$, $P$ là giao điểm của $SC$ với $\text{mp}(MND)$. Tính tỉ số $\dfrac{CP}{CS}$.*

**Phân tích.** Để tính $\dfrac{CP}{CS}$, trước tiên ta xác định giao điểm $P$. Để tìm giao điểm $P$ nếu không nhìn thấy sự tồn tại một đường thẳng thuộc $(MND)$ có giao điểm với $SC$ thì thông thường ta xác định một $\text{mp}(Q)$ (mặt phẳng phụ) chứa $SC$ và có giao tuyến với $(MND)$, giao điểm của giao tuyến đó với $SC$ chính là $P$. Việc xác định $\text{mp}(Q)$ có ý nghĩa nhất định trong việc tính tỉ số $\dfrac{CP}{CS}$. Nếu không tạo thêm mặt phẳng chứa $SC$ thì hiện tại, từ giả thiết, ta xác định được ba mặt phẳng $(SBC)$, $(SCD)$ và $(SAC)$ chứa $SC$ và có giao tuyến với $\text{mp}(MND)$. Nếu chọn $(Q)$ là $\text{mp}(SBC)$ thì ta có cách giải thứ nhất như sau:

### Cách giải 1
<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-20-bai14-cach1.svg' | relative_url }}" alt="Hình vẽ Cách giải 1 Bài toán 14">
</figure>

Trong $\text{mp}(ABCD)$ từ $D$ dựng đường thẳng song song với $AB$ cắt đường $BC$ tại $E$. Khi đó $ABCE$ là hình bình hành và $C$ là trung điểm của $BE$. Ta có:

$$MN \parallel AB \Rightarrow DE \parallel MN \Rightarrow DE \subset (MND) \Rightarrow (MND) \cap (SBC) = NE.$$

Khi đó $P$ là giao điểm của $NE$ và $SC$. Vì $C$ là trung điểm của $BE$ và $N$ là trung điểm của $SB$ nên $P$ là trọng tâm của tam giác $SBE \Rightarrow \dfrac{CP}{CS} = \dfrac{1}{3}$.

Nếu chọn $(Q)$ là mặt phẳng $(SCD)$ thì ta có cách giải thứ hai.

### Cách giải 2
<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-21-bai14-cach2.svg' | relative_url }}" alt="Hình vẽ Cách giải 2 Bài toán 14">
</figure>

Gọi $H$ là giao điểm của $AB$ và $CD$. Trong $\text{mp}(SAB)$ gọi $K$ là giao điểm của $MN$ và $SH$. Khi đó $(SCD) \cap (MND) = DK \Rightarrow P$ là giao điểm của $SC$ và $DK$. Từ giả thiết suy ra $K$ là trung điểm của $SH$. Từ giả thiết $BC$ và $AD$ là hai đáy của hình thang và $AD = 2BC$ ta suy ra $C$ là trung điểm của $DH$. Do đó $P$ là trọng tâm của tam giác $SDH \Rightarrow \dfrac{CP}{CS} = \dfrac{1}{3}$.

Nếu chọn $(Q)$ là mặt phẳng $(SAC)$ thì ta có cách giải thứ ba.

### Cách giải 3
<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-22-bai14-cach3.svg' | relative_url }}" alt="Hình vẽ Cách giải 3 Bài toán 14">
</figure>

Gọi $O$ là giao điểm của $AC$ và $BD$, khi đó trong $\text{mp}(SBD)$ ta có $SO$ và $DN$ cắt nhau tại $T \Rightarrow (SAC) \cap (MND) = MT \Rightarrow P$ là giao điểm của $SC$ và $MT$. Trong tam giác $SBD$ với giả thiết $N$ là trung điểm của $SB$ và $\dfrac{OB}{OD} = \dfrac{BC}{AD} = \dfrac{1}{2}$. Áp dụng định lý Menelaus cho $\triangle SBO$ và cát tuyến $NTD$ ta tính được $\dfrac{TS}{TO} = \dfrac{3}{2}$.

Gọi $I$ là giao điểm của $MP$ và $AC$. Khi đó trong tam giác $SAI$ ta có $M$ là trung điểm của $SA$ và $\dfrac{TS}{TO} = \dfrac{3}{2}$, sử dụng định lý Menelaus cho $\triangle SAO$ với cát tuyến $MTI$ ta tính được $\dfrac{OA}{OI} = \dfrac{1}{2}$, mà $\dfrac{OC}{OA} = \dfrac{1}{2}$ nên $C$ là trung điểm của $AI$. Do đó $P$ là trọng tâm của tam giác $SAI \Rightarrow \dfrac{CP}{CS} = \dfrac{1}{3}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-23-bai14-cach3-sai.svg' | relative_url }}" alt="Tam giác SAI trong Cách giải 3 Bài toán 14">
</figure>

*Nhận xét.* Đối với cách giải 3 việc xác định điểm $P$ không khó, tuy nhiên việc tính tỉ số $\dfrac{CP}{CS}$ đã gặp khó khăn hơn rất nhiều. Ta có thể tạo $\text{mp}(Q)$ chứa $SC$ và chứa một đường song song với $MN$ như sau:

### Cách giải 4
<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-24-bai14-cach4.svg' | relative_url }}" alt="Hình vẽ Cách giải 4 Bài toán 14">
</figure>

Gọi $J$ là trung điểm của $AD$. Do $AD = 2BC$ nên $ABCJ$ là hình bình hành $\Rightarrow JC \parallel AB$. Gọi $F$ là giao điểm của $SJ$ với $MD \Rightarrow F$ là trọng tâm của tam giác $SAD$. Từ giả thiết suy ra $MN \parallel JC$, do đó giao tuyến của $\text{mp}(MND)$ với $(SJC)$ là đường thẳng $d$ qua $F$ và song song với $JC$, suy ra $P$ là giao điểm của $d$ và $SC$. Trong tam giác $SJC$ có $\dfrac{CP}{CS} = \dfrac{JF}{JS} = \dfrac{1}{3}$.

Tiếp theo, ta có thể tạo ra mặt phẳng mới chứa $SC$ và chứa một đường song song với $MN$ như sau:

### Cách giải 5
<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-25-bai14-cach5.svg' | relative_url }}" alt="Hình vẽ Cách giải 5 Bài toán 14">
</figure>

Gọi $H$ là trung điểm của $BD$, $E$ là trung điểm của $AB$; $K$ là giao điểm của $SH$ với $ND$. Khi đó $K$ là trọng tâm của tam giác $SBD \Rightarrow \dfrac{HK}{HS} = \dfrac{1}{3}$.

Do $AD = 2BC$ nên ta có $BCHE$ là hình bình hành $\Rightarrow HC \parallel MN$, do đó giao tuyến của $\text{mp}(MND)$ với $(SHC)$ là đường thẳng $d'$ đi qua $K$ và song song với $HC$, suy ra $P$ là giao điểm của $d'$ và $SC$.

Khi đó, trong tam giác $SHC$ có $\dfrac{CP}{CS} = \dfrac{HK}{HS} = \dfrac{1}{3}$.

Ta có thể tạo ra mặt phẳng chứa $SC$ và một đường song song với $MD$ như sau:

### Cách giải 6
<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-26-bai14-cach6.svg' | relative_url }}" alt="Hình vẽ Cách giải 6 Bài toán 14">
</figure>

Gọi $E$ là điểm đối xứng với $A$ qua $D$, khi đó $SE \parallel MD$. Trong $\text{mp}(ABCD)$, gọi $K$ là giao điểm của $EC$ và $AB$. Trong $\text{mp}(SAK)$, gọi $Q$ là giao điểm của $MN$ và $SK$. Lúc này, $Q$ là một điểm chung của $(SEC)$ và $(MND)$; giao tuyến $d$ của chúng đi qua $Q$ song song với $SE$, $d$ cắt $SC$ tại $P$ và cắt $EK$ tại $H$.

Do $M, N$ lần lượt là trung điểm $SA$ và $SB$ nên $Q$ là trung điểm của $SK$ và $H$ là trung điểm của $EK$. Mặt khác $AD = 2BC \Rightarrow BC = \dfrac{1}{4}AE \Rightarrow KC = \dfrac{1}{4}KE \Rightarrow C$ là trung điểm của $KH$. Từ $Q$ là trung điểm của $SK$, $C$ là trung điểm của $KH$, suy ra $P$ là trọng tâm của tam giác $SKH \Rightarrow \dfrac{CP}{CS} = \dfrac{1}{3}$.

Ta có thể tạo ra mặt phẳng chứa $SC$ và một đường thẳng song song với $ND$ như sau:

### Cách giải 7
<figure class="thtt-fig">
  <img src="{{ '/public/thtt/493/figures/hinh-27-bai14-cach7.svg' | relative_url }}" alt="Hình vẽ Cách giải 7 Bài toán 14">
</figure>

Gọi $E$ là điểm đối xứng với $B$ qua $D$, khi đó $SE \parallel DN$. Trong $\text{mp}(ABCD)$, gọi $K$ là giao điểm của $EC$ và $AB$. Trong $\text{mp}(SAB)$, gọi $Q$ là giao điểm của $MN$ và $SK$, $Q$ là trung điểm của $SK$. Lúc này $Q$ là một điểm chung của $(MND)$ và $(SEC)$ và giao tuyến $d$ của chúng đi qua $Q$ và song song với $SE$, $d$ cắt $SC$ tại $P$ và $EK$ tại $F$, $F$ là trung điểm của $KE$. Kéo dài $AD$ cắt $EK$ tại $H$, khi đó $H$ là trung điểm của $CE$. Đến đây, ta chứng minh được $C$ là trung điểm của $KF$, suy ra $P$ là trọng tâm của $\triangle SKF \Rightarrow \dfrac{CP}{CS} = \dfrac{1}{3}$.

*Nguyễn Anh Vũ (GV THPT Nguyễn Bỉnh Khiêm, Hoài Ân, Bình Định)*

*Nhận xét (Lê Mai, Hà Nội):* Việc chọn mặt phẳng phụ chứa $SC$ trong bài toán để xác định vị trí điểm $P$ đã góp phần quan trọng để tính được tỉ số $\dfrac{CP}{CS}$. Cách giải 4 và cách giải 5 lưu ý với chúng ta rằng không nên dựa vào cái có sẵn, đôi lúc cái có sẵn gây trở ngại cho công việc và kìm hãm sự sáng tạo, chẳng hạn như cách giải 3. Ngoài 7 cách giải của tác giả Nguyễn Anh Vũ, Tòa soạn không nhận được thêm cách giải nào khác của các bạn đọc gửi về.

## Bài toán 16 (Đề xuất mới)
*Cho tam giác $ABC$ vuông cân tại $A$. Gọi $M, N$ lần lượt là trung điểm của $AB, AC$. Kẻ $NH$ vuông góc với $CM$ ($H \in CM$). Chứng minh rằng tam giác $ABH$ cân.*

*Đậu Công Nho (GV THCS Cao Xuân Huy, Diễn Châu, Nghệ An)*
