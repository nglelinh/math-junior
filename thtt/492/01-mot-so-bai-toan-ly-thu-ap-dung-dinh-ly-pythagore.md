---
layout: thtt_article
title: "Một số bài toán lý thú áp dụng định lý Pythagore"
slug: 01-mot-so-bai-toan-ly-thu-ap-dung-dinh-ly-pythagore
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Văn Hiếu (GV THCS Vinh Hưng, Phú Lộc, Thừa Thiên Huế)"
issue: 492
month: "06"
year: 2018
magazine_pages: "1–2"
pages: [3, 4]
lang: vi
permalink: /thtt/492/01-mot-so-bai-toan-ly-thu-ap-dung-dinh-ly-pythagore/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/photos/header-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học Cơ sở">
</figure>

Định lý Pythagore là định lý được áp dụng cho các tam giác vuông hết sức quan trọng của hình học Euclid. Cho tới giờ có rất nhiều cách chứng minh định lý Pythagore khác nhau, trong đó có một cách chứng minh khá đẹp của một người Mỹ là James A. Garfield (1831–1881):

### Bài toán 1 *(Chứng minh của J. A. Garfield)*
Cho hình thang vuông $ABCD$ ($AB \parallel CD$, $AD$ là cạnh bên vuông góc với đáy) và $AB + CD = AD$. Trên cạnh $AD$ lấy điểm $M$ sao cho $AM = CD$. Đặt $BM = a$, $AM = b$, $AB = c$. Chứng minh $a^2 = b^2 + c^2$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/figures/hinh-01-pythagore-garfield.svg' | relative_url }}" alt="Hình thang vuông ABCD chứng minh định lý Pythagore của Garfield">
</figure>

**Chứng minh.** Ta có $\triangle ABM = \triangle DMC$ (c.g.c), suy ra $MB = MC$ và $\widehat{BMC} = 90^\circ$ nên $\triangle MBC$ là tam giác vuông cân. Do đó:

$$S_{ABCD} = 2S_{ABM} + S_{MBC} \Rightarrow \frac{(b + c)^2}{2} = \frac{2bc}{2} + \frac{a^2}{2} \Rightarrow b^2 + c^2 = a^2.$$

### Bài toán 2
Cho tam giác $ABC$ vuông tại $A$. Đặt $AB = c$, $AC = b$, $BC = a$ ($a > b > c > 0$). Chứng minh rằng $(ak)^2 = (bk)^2 + (ck)^2$ ($k > 0, k \in \mathbb{R}$).

**Chứng minh.** Áp dụng định lý Pythagore ta có $a^2 = b^2 + c^2$. Nhân hai vế với $k^2$ ($k > 0$) ta được $(ak)^2 = (bk)^2 + (ck)^2$. Từ đó nhân các bộ ba Pythagore cơ sở $(3; 4; 5)$, $(5; 12; 13)$, $(7; 24; 25)$ với $k > 0$ ta thu được vô số bộ ba Pythagore khác.

### Bài toán 3
Cho tam giác $ABC$. Từ một điểm $M$ bất kỳ, gọi $M_1, M_2, M_3$ lần lượt là hình chiếu của $M$ trên $AB, BC, CA$. Chứng minh:

$$AM_1^2 + BM_2^2 + CM_3^2 = AM_3^2 + CM_2^2 + BM_1^2.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/figures/hinh-02-pythagore-b3.svg' | relative_url }}" alt="Điểm M và các hình chiếu M1, M2, M3 trên ba cạnh tam giác ABC">
</figure>

**Chứng minh.** Trong cả 4 trường hợp ($M$ nằm trong tam giác, $M$ trùng một đỉnh, $M$ nằm trên cạnh, $M$ nằm ngoài tam giác), áp dụng định lý Pythagore ta đều có:

$$AM_1^2 + BM_2^2 + CM_3^2 = (AM^2 - MM_1^2) + (BM^2 - MM_2^2) + (CM^2 - MM_3^2)$$

$$= (AM^2 - MM_3^2) + (BM^2 - MM_1^2) + (CM^2 - MM_2^2) = AM_3^2 + BM_1^2 + CM_2^2.$$

### Bài toán 4
Trong không gian cho ba tia chung gốc $Ox, Oy, Oz$ sao cho $\widehat{xOy} = 90^\circ$, $\widehat{yOz} = 120^\circ$, $\widehat{xOz} = 60^\circ$. Lấy $A, B, C$ thuộc $Ox, Oy, Oz$ sao cho $OA = OB = OC = a$. Chứng minh $\triangle ABC$ là tam giác vuông.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/figures/hinh-03-pythagore-b4.svg' | relative_url }}" alt="Ba tia Ox, Oy, Oz và tam giác ABC">
</figure>

**Chứng minh.** $\triangle OAC$ đều nên $AC^2 = a^2$ $(1)$; $\triangle OAB$ vuông cân nên $AB^2 = 2a^2$ $(2)$; $\triangle OBC$ cân tại $O$ có $\widehat{BOC} = 120^\circ$ nên $BC^2 = 3a^2$ $(3)$. Từ $(1), (2), (3)$ suy ra $BC^2 = AB^2 + AC^2$, vậy $\triangle ABC$ vuông tại $A$.

### Bài toán 5
Cho $\triangle ABC$ vuông tại $A$, $AH \perp BC$ ($H \in BC$). Lấy $D$ giữa $A$ và $H$; trên tia đối tia $HA$ lấy $E$ sao cho $AD = HE$. Đường thẳng vuông góc $AH$ tại $D$ cắt $AC$ tại $F$. Chứng minh $BE \perp FE$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/figures/hinh-04-pythagore-b5.svg' | relative_url }}" alt="Hình vẽ Bài toán 5">
</figure>

**Chứng minh.** Do $AD = HE$ nên $AH = DE$. Theo Pythagore:

$$EB^2 + EF^2 = BH^2 + HE^2 + DE^2 + DF^2 = AB^2 - AH^2 + AD^2 + AH^2 + AF^2 - AD^2 = AB^2 + AF^2 = BF^2.$$

Suy ra $\triangle EBF$ vuông tại $E$, hay $BE \perp FE$.

### Bài toán 6
Cho hình vuông $ABCD$ ($AB = a$), $M$ thuộc cạnh $BC$. Tia $Ax \perp AM$ cắt $CD$ tại $K$. Gọi $I$ là trung điểm $MK$, tia $AI$ cắt $CD$ tại $E$. Chứng minh chu vi $\triangle CME$ không đổi.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/492/figures/hinh-05-pythagore-b6.svg' | relative_url }}" alt="Hình vuông ABCD và tam giác CME">
</figure>

**Chứng minh.** Ta có $\widehat{A_1} = \widehat{A_3} \Rightarrow \cos\widehat{A_3} = \cos\widehat{A_1} \Rightarrow \dfrac{AB}{AM} = \dfrac{AD}{AK} \Rightarrow AM = AK$. Vậy $\triangle AKM$ cân tại $A$ nên $AE$ là trung trực của $KM \Rightarrow EK = EM$. Đặt $MC = b \Rightarrow BM = a - b$. Theo Pythagore trong $\triangle BAM$: $AM^2 = a^2 + (a - b)^2 = 2a^2 - 2ab + b^2 \Rightarrow KM^2 = 2AM^2 = 4a^2 - 4ab + 2b^2$. Suy ra $KC^2 = KM^2 - MC^2 = (2a - b)^2 \Rightarrow KC = 2a - b$. Vậy chu vi $\triangle CME$ là $EM + EC + MC = KC + MC = 2a$ (không đổi).

### Bài tập tự luyện
- **Bài toán 7.** Người ta treo một sợi dây ở nóc nhà $A$, khi thả thẳng chạm đất ở $B$ ($AB \perp$ mặt đất) còn thừa $2\text{ m}$. Kéo căng mút dây chạm đất tại $C$ cách $B$ khoảng $6\text{ m}$. Tính chiều cao $AB$.
- **Bài toán 8.** Cho hình chữ nhật $ABCD$ ($AB > AD$). Kẻ $AH \perp BD$, kéo dài cắt $CD$ tại $K$. Trên tia $AH$ lấy $L$ sao cho $AL = HK$. Đường vuông góc $AK$ tại $L$ cắt $AB$ tại $S$. Chứng minh $ASKD$ là hình chữ nhật.
- **Bài toán 9.** Tính diện tích và chu vi tấm bìa gồm các tam giác vuông nối tiếp có cạnh $12$, $4$, $3$, $16$ như hình vẽ.
- **Bài toán 10.** Cho $\triangle ABC$ vuông tại $A$, chu vi bằng $36$ và $\dfrac{AB}{3} = \dfrac{AC}{4}$. Tính độ dài mỗi cạnh.
