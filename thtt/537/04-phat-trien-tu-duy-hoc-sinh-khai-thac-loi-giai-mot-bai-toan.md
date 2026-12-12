---
layout: thtt_article
title: "Phát triển tư duy của học sinh qua việc khai thác lời giải một bài toán"
slug: "04-phat-trien-tu-duy-hoc-sinh-khai-thac-loi-giai-mot-bai-toan"
section: "Diễn đàn dạy học toán"
author: "Lê Quang Hào (GV THPT chuyên Huỳnh Mẫn Đạt, Kiên Giang)"
issue: 537
month: 3
year: 2022
magazine_pages: "12–15"
pages: "12–15"
lang: vi
permalink: /thtt/537/04-phat-trien-tu-duy-hoc-sinh-khai-thac-loi-giai-mot-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/photos/sec-dien-dan.webp' | relative_url }}" alt="Chuyên mục Diễn đàn dạy học toán">
</figure>

Trong tình hình hiện nay, khi mà các loại sách tham khảo của các bộ môn nói chung và của bộ môn Toán nói riêng phát hành nhiều, điều này phần nào giúp học sinh củng cố, nâng cao kiến thức nhưng cũng có mặt trái của nó là làm cho học sinh ỷ lại, chây lười trong học tập, trong đó có một bộ phận không nhỏ là học sinh khá, giỏi. Thường khi đọc xong một đề toán, các em ít chịu khó suy nghĩ để tìm tòi lời giải mà các em đọc lời giải có sẵn, chính vì vậy tư duy của các em ít được phát triển. Trong quá trình giảng dạy ở cấp THPT và đặc biệt là những lớp chuyên, lớp chọn tôi thường yêu cầu các em tự tìm tòi lấy lời giải của bài toán nêu ra. Sau mỗi bài toán tôi hay đặt câu hỏi cho học sinh: Bài toán này còn có cách giải nào khác không? Bài toán này có thể tổng quát được không?

Từ những câu hỏi như thế này mà học sinh có ý thức hơn trong việc tìm tòi các lời giải của một bài toán, từ đó gây hứng thú cho học sinh trong việc học bộ môn Toán và phần nào phát triển tư duy của các em. Sau đây là một số bài toán minh chứng cho điều tôi trình bày ở trên.

**Bài toán 1.** *Qua trọng tâm $G$ của tam giác $ABC$ ta kẻ đường thẳng $(d)$ cắt các cạnh $AB, AC$ lần lượt tại $P$ và $Q$. Chứng minh rằng:*
$$\frac{BP}{PA} + \frac{CQ}{QA} = 1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-04-1.svg' | relative_url }}" alt="Hình vẽ Bài toán 1: đường thẳng qua trọng tâm tam giác">
</figure>

**Cách giải 1.** *Sử dụng phương pháp vẽ đường phụ và tính chất của tam giác đồng dạng.*

Qua $B, C$ ta kẻ các đường thẳng $B_x, C_y$ song song với $AG$. Gọi $M$ là trung điểm của $BC$, $B_1 = (d) \cap B_x,\ C_1 = (d) \cap C_y$. Ta có:
$$\triangle BB_1P \sim \triangle AGP \Rightarrow \frac{BB_1}{AG} = \frac{BP}{PA} \quad (1).$$
Tương tự, ta có:
$$\triangle CC_1Q \sim \triangle AGQ \Rightarrow \frac{CC_1}{AG} = \frac{CQ}{QA} \quad (2).$$
Cộng $(1)$ và $(2)$ theo từng vế ta được:
$$\frac{BP}{PA} + \frac{CQ}{QA} = \frac{BB_1 + CC_1}{AG} \quad (3).$$
Mặt khác, do $GM$ là đường trung bình của hình thang $BB_1C_1C$ nên
$$BB_1 + C_1C = 2GM = AG \quad (4).$$
Thay $(4)$ vào $(3)$ ta được đpcm.

**Cách giải 2.** *Sử dụng phương pháp vectơ.*

Đặt $\overrightarrow{AB} = \vec{u},\ \overrightarrow{AC} = \vec{v},\ \dfrac{BP}{PA} = m,\ \dfrac{CQ}{QA} = n,\ \dfrac{PG}{PQ} = l$. Ta có:
$$\overrightarrow{AG} = \frac{2}{3}\overrightarrow{AM} = \frac{1}{3}\overrightarrow{AB} + \frac{1}{3}\overrightarrow{AC} = \frac{1}{3}\vec{u} + \frac{1}{3}\vec{v} \quad (1).$$
Mặt khác:
$$\overrightarrow{AG} = \overrightarrow{AP} + \overrightarrow{PG} = \frac{1}{m + 1}\overrightarrow{AB} + l\overrightarrow{PQ} = \frac{1}{m + 1}\overrightarrow{AB} + l\left(\overrightarrow{AQ} - \overrightarrow{AP}\right)$$
$$= \frac{1}{m + 1}\overrightarrow{AB} + \frac{l}{n + 1}\overrightarrow{AC} - \frac{l}{m + 1}\overrightarrow{AB} = \frac{1 - l}{m + 1}\vec{u} + \frac{l}{n + 1}\vec{v} \quad (2).$$
Lấy $(2)$ trừ $(1)$ theo vế, ta có:
$$\left(\frac{1 - l}{m + 1} - \frac{1}{3}\right)\vec{u} + \left(\frac{l}{n + 1} - \frac{1}{3}\right)\vec{v} = \vec{0},$$
do $\vec{u} \ne \vec{0},\ \vec{v} \ne \vec{0}$ và chúng không cùng phương nên ta có:
$$\begin{cases} \dfrac{1 - l}{m + 1} = \dfrac{1}{3} \\ \dfrac{l}{n + 1} = \dfrac{1}{3}. \end{cases}$$
Từ hệ ta được: $m + n = 1$ hay $\dfrac{BP}{PA} + \dfrac{CQ}{QA} = 1$ (đpcm).

**Cách giải 3.** *Sử dụng tỉ số diện tích của hai tam giác.*

Đặt $S = S_{ABC},\ S' = S_{APQ},\ S_1 = S_{ABM},\ S'_1 = S_{APG},\ S_2 = S_{AMC},\ S'_2 = S_{AQG}$.

Nhận xét: $S_1 = S_2 = \dfrac{1}{2}S;\ S'_1 + S'_2 = S'$.

Áp dụng công thức $S = \dfrac{1}{2}bc\sin A$, ta có:
$$\frac{S'}{S} = \frac{AP \cdot AQ}{AB \cdot AC} \quad (1), \qquad \frac{S'_1}{S_1} = \frac{AP \cdot AG}{AB \cdot AM} = \frac{2}{3}\frac{AP}{AB}, \qquad \frac{S'_2}{S_2} = \frac{AQ \cdot AG}{AC \cdot AM} = \frac{2}{3}\frac{AQ}{AC}$$
$$\Rightarrow \frac{S'_1}{S_1} + \frac{S'_2}{S_2} = \frac{2}{3}\left(\frac{AP}{AB} + \frac{AQ}{AC}\right).$$
Từ nhận xét trên ta có:
$$\frac{S'}{S} = \frac{1}{3}\left(\frac{AP}{AB} + \frac{AQ}{AC}\right) \quad (2).$$
So sánh $(1)$ và $(2)$ ta được:
$$\frac{AP \cdot AQ}{AB \cdot AC} = \frac{1}{3}\left(\frac{AP}{AB} + \frac{AQ}{AC}\right) \Leftrightarrow 3AP \cdot AQ = AP \cdot AC + AQ \cdot AB$$
$$\Leftrightarrow \frac{AB}{AP} + \frac{AC}{AQ} = 3 \Leftrightarrow \frac{BP}{PA} + \frac{CQ}{QA} = 1 \quad (\text{đpcm}).$$

Từ chỗ tìm tòi được các lời giải của bài toán 1, tôi đặt câu hỏi cho học sinh: liệu bài toán trên còn có thể mở rộng được trong không gian hay không? Tôi đã hướng dẫn và cho các em khá, giỏi làm bài toán sau:

**Bài toán 2.** *Qua trọng tâm $G$ của tứ diện $ABCD$ vẽ mặt phẳng $(\alpha)$ cắt các cạnh $AB, AC, AD$ lần lượt tại $P, Q, R$. Chứng minh rằng:*
$$\frac{BP}{PA} + \frac{CQ}{QA} + \frac{DR}{RA} = 1.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/537/figures/fig-04-2.svg' | relative_url }}" alt="Hình vẽ Bài toán 2: mặt phẳng qua trọng tâm tứ diện">
</figure>

**Cách giải 1.** *Sử dụng phương pháp vẽ đường phụ và tính chất của tam giác đồng dạng.*

Qua $B, C, D$ kẻ các đường thẳng $B_x, C_y, D_z$ song song với $AG$. Gọi $G_1$ là trọng tâm của tam giác $BCD$ và $B_1 = GP \cap B_x,\ C_1 = GQ \cap C_y,\ D_1 = GR \cap D_z,\ N = GR \cap B_1C_1,\ M = BC \cap DG_1$.

Do $G_1$ là trọng tâm của tam giác $BCD$ nên $M$ là trung điểm của $BC$, mặt khác từ cách dựng trên suy ra $MN \parallel BB_1 \parallel CC_1$. Từ đó suy ra $N$ là trung điểm của $B_1C_1$ và $\dfrac{DG_1}{DM} = \dfrac{D_1G}{D_1N} = \dfrac{2}{3}$.

Ta có: $\triangle BB_1P \sim \triangle AGP \Rightarrow \dfrac{BP}{PA} = \dfrac{BB_1}{AG} \ (1)$.

Tương tự: $\dfrac{CQ}{QA} = \dfrac{CC_1}{AG} \ (2)$, $\dfrac{DR}{RA} = \dfrac{DD_1}{AG} \ (3)$.

Cộng theo vế $(1), (2), (3)$ ta có:
$$\frac{BP}{PA} + \frac{CQ}{QA} + \frac{DR}{RA} = \frac{BB_1 + CC_1 + DD_1}{AG} \quad (4).$$
Dễ dàng chứng minh được:
$$GG_1 = \frac{1}{3}DD_1 + \frac{2}{3}MN = \frac{1}{3}DD_1 + \frac{1}{3}(BB_1 + CC_1) \Rightarrow BB_1 + CC_1 + DD_1 = 3GG_1 = AG \quad (5).$$
Thay $(5)$ vào $(4)$ ta có: $\dfrac{BP}{PA} + \dfrac{CQ}{QA} + \dfrac{DR}{RA} = 1$ (đpcm).

**Cách giải 2.** *Sử dụng phương pháp vectơ.*

Gọi $E = GP \cap QR$, $G_1$ là trọng tâm của tam giác $BCD$.

Đặt $\overrightarrow{AB} = \vec{u},\ \overrightarrow{AC} = \vec{v},\ \overrightarrow{AD} = \vec{w},\ \dfrac{BP}{PA} = m,\ \dfrac{CQ}{QA} = n,\ \dfrac{DR}{RA} = l,\ \dfrac{PG}{PE} = k,\ \dfrac{QE}{QR} = r$.

Do $\dfrac{BP}{PA} = m \Rightarrow \dfrac{PA}{PB} = \dfrac{1}{m} \Rightarrow \dfrac{PA}{AB} = \dfrac{1}{m + 1} \Rightarrow \overrightarrow{AP} = \dfrac{1}{m + 1}\vec{u}$.

Tương tự: $\overrightarrow{AQ} = \dfrac{1}{n + 1}\vec{v},\ \overrightarrow{AR} = \dfrac{1}{l + 1}\vec{w}$.

Mặt khác:
$$\overrightarrow{AG} = \frac{3}{4}\overrightarrow{AG_1} = \frac{1}{4}\left(\overrightarrow{AB} + \overrightarrow{AC} + \overrightarrow{AD}\right) = \frac{1}{4}(\vec{u} + \vec{v} + \vec{w}) \quad (1).$$
Ta lại có:
$$\overrightarrow{AG} = \overrightarrow{AP} + \overrightarrow{PG} = \overrightarrow{AP} + k\overrightarrow{PE} = \overrightarrow{AP} + k\left(\overrightarrow{AE} - \overrightarrow{AP}\right)$$
$$= (1 - k)\overrightarrow{AP} + k\overrightarrow{AE} = (1 - k)\overrightarrow{AP} + k\left(\overrightarrow{AQ} + \overrightarrow{QE}\right) = (1 - k)\overrightarrow{AP} + k\overrightarrow{AQ} + k\overrightarrow{QE} \quad (2).$$
Mà $\overrightarrow{QE} = r\overrightarrow{QR} = r\overrightarrow{AR} - r\overrightarrow{AQ} \ (3)$, thay $(3)$ vào $(2)$ ta được:
$$\overrightarrow{AG} = (1 - k)\overrightarrow{AP} + (k - kr)\overrightarrow{AQ} + kr\overrightarrow{AR} = \frac{1 - k}{m + 1}\vec{u} + \frac{k - kr}{n + 1}\vec{v} + \frac{kr}{l + 1}\vec{w} \quad (4).$$
So sánh $(1)$ và $(4)$ ta được:
$$\left(\frac{1 - k}{m + 1} - \frac{1}{4}\right)\vec{u} + \left(\frac{k - kr}{n + 1} - \frac{1}{4}\right)\vec{v} + \left(\frac{kr}{l + 1} - \frac{1}{4}\right)\vec{w} = \vec{0},$$
do $\vec{u} \ne \vec{0},\ \vec{v} \ne \vec{0},\ \vec{w} \ne \vec{0}$ và chúng không đồng phẳng nên ta có:
$$\begin{cases} \dfrac{1 - k}{m + 1} - \dfrac{1}{4} = 0 \\ \dfrac{k - kr}{n + 1} - \dfrac{1}{4} = 0 \\ \dfrac{kr}{l + 1} - \dfrac{1}{4} = 0. \end{cases}$$
Từ hệ ta được: $m + n + l = 1$ hay $\dfrac{BP}{PA} + \dfrac{CQ}{QA} + \dfrac{DR}{RA} = 1$ (đpcm).

**Cách giải 3.** *Sử dụng tỉ số thể tích của hai khối đa diện.*

Đặt $V_1 = V_{APQG},\ V_2 = V_{AQRG},\ V_3 = V_{ARPG},\ V = V_{APQR},\ V'_1 = V_{ABCG_1},\ V'_2 = V_{ACDG_1},\ V'_3 = V_{ADBG_1},\ V' = V_{ABCD}$.

Ta có:
$$\frac{V_1}{V'_1} = \frac{AP \cdot AQ \cdot AG}{AB \cdot AC \cdot AG_1} = \frac{3}{4}\frac{AP \cdot AQ}{AB \cdot AC} \quad (1),$$
$$\frac{V_2}{V'_2} = \frac{AR \cdot AQ \cdot AG}{AD \cdot AC \cdot AG_1} = \frac{3}{4}\frac{AR \cdot AQ}{AD \cdot AC} \quad (2),$$
$$\frac{V_3}{V'_3} = \frac{AP \cdot AR \cdot AG}{AB \cdot AD \cdot AG_1} = \frac{3}{4}\frac{AP \cdot AR}{AB \cdot AD} \quad (3),$$
$$V'_1 = V'_2 = V'_3 = \frac{1}{3}V', \qquad V_1 + V_2 + V_3 = V, \qquad \frac{V}{V'} = \frac{AP \cdot AQ \cdot AR}{AB \cdot AC \cdot AD} \quad (4).$$
Cộng $(1), (2), (3)$ theo từng vế ta có:
$$\frac{V_1}{V'_1} + \frac{V_2}{V'_2} + \frac{V_3}{V'_3} = \frac{3}{4}\left(\frac{AP \cdot AQ}{AB \cdot AC} + \frac{AQ \cdot AR}{AC \cdot AD} + \frac{AR \cdot AP}{AD \cdot AB}\right)$$
$$\Rightarrow \frac{V}{V'} = \frac{1}{4}\left(\frac{AP \cdot AQ}{AB \cdot AC} + \frac{AQ \cdot AR}{AC \cdot AD} + \frac{AR \cdot AP}{AD \cdot AB}\right) \quad (5).$$
So sánh $(4)$ và $(5)$ ta được:
$$\frac{AP \cdot AQ \cdot AR}{AB \cdot AC \cdot AD} = \frac{1}{4}\left(\frac{AP \cdot AQ}{AB \cdot AC} + \frac{AQ \cdot AR}{AC \cdot AD} + \frac{AP \cdot AR}{AB \cdot AD}\right)$$
$$\Leftrightarrow \frac{AB}{AP} + \frac{AC}{AQ} + \frac{AD}{AR} = 4 \Leftrightarrow \frac{BP}{PA} + \frac{CQ}{QA} + \frac{DR}{RA} = 1.$$

## BÀI TẬP

1. Cho tam giác $ABC$, $M$ là trung điểm của $BC$. Qua điểm $I$ cố định trên đoạn $AM$ ta kẻ đường thẳng $(d)$ cắt các cạnh $AB, AC$ lần lượt tại $P$ và $Q$. Chứng minh tỉ số $\dfrac{BP}{PA} + \dfrac{CQ}{QA}$ không đổi.
2. Cho tứ diện $ABCD$. Gọi $G_1$ là trọng tâm của tam giác $BCD$ và $I$ là điểm cố định trên đoạn $AG_1$. Mặt phẳng $(\alpha)$ qua $I$ cắt các cạnh $AB, AC, AD$ lần lượt tại $P, Q, R$. Chứng minh tỉ số $\dfrac{BP}{PA} + \dfrac{CQ}{QA} + \dfrac{DR}{RA}$ không đổi.

Qua việc tìm tòi các lời giải và tổng quát hóa của một bài toán giúp cho học sinh hứng thú hơn trong việc học tập bộ môn Toán; từ đó tỉ lệ học sinh giỏi, học sinh đậu đại học của những học sinh mà tôi giảng dạy ngày càng cao. Đặc biệt bài toán 2) được chọn làm đề thi học sinh giỏi Đồng bằng sông Cửu Long.

Trên đây là một vài suy nghĩ, tìm tòi của bản thân trong quá trình dạy học. Rất mong sự đóng góp của quý đồng nghiệp.
