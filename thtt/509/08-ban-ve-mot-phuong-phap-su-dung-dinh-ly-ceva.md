---
layout: thtt_article
title: "Bàn về một phương pháp sử dụng định lý Ceva"
slug: 08-ban-ve-mot-phuong-phap-su-dung-dinh-ly-ceva
section: "Phương pháp giải toán"
author: "Trần Trung Dũng (B12D48, Bộ Công an)"
issue: 509
month: "11"
year: 2019
magazine_pages: "32–37"
pages: [34, 35, 36, 37, 38, 39]
lang: vi
permalink: /thtt/509/08-ban-ve-mot-phuong-phap-su-dung-dinh-ly-ceva/
---

<figure class="thtt-fig">
<img src="{{ '/public/thtt/509/photos/header-phuong-phap-giai-toan.webp' | relative_url }}" alt="Mục Phương pháp giải toán">
</figure>

Định lý Ceva là một định lý vô cùng quan trọng trong hình học, đặc biệt là trong chứng minh ba đường thẳng đồng quy. Nó thường được sử dụng để chứng minh ba đường thẳng đồng quy trong trường hợp ba đường thẳng đó đi qua 3 đỉnh của một tam giác. Thông thường chúng ta thường tìm giao điểm của các đường thẳng đó với các cạnh đối diện, và tính toán các tỉ lệ mà các điểm đó chia các cạnh rồi chứng minh tích của chúng bằng 1 (đối với định lý Ceva dạng hình học), hay bằng $-1$ (đối với định lý Ceva dạng đại số). Tuy nhiên việc tìm các giao điểm đó cũng như tính toán các tỉ số không phải lúc nào cũng dễ chịu, khi mà hình vẽ quá phức tạp, hay khó nhìn thì việc tìm các giao điểm đó ra rồi cố gắng tính toán các tỉ số không phải là một cách hay. Bài viết này trình bày một phương pháp xử lý các tình huống như vậy, và trong nhiều ví dụ thì cách sử dụng định lý Ceva theo phương pháp này thực sự là tối ưu nhất.

## I. LÝ THUYẾT CƠ SỞ

Trước hết xin phát biểu lại định lý Ceva (dạng đại số) để các bạn tiện theo dõi.

**Định lý Ceva.** *Cho tam giác $ABC$. Các điểm $M, N, P$ (khác $A, B, C$) lần lượt nằm trên các đường thẳng $BC, CA, AB$. Khi đó $AM, BN, CP$ đồng quy hoặc đôi một song song khi và chỉ khi*

$$\frac{\overline{MB}}{\overline{MC}} \cdot \frac{\overline{NC}}{\overline{NA}} \cdot \frac{\overline{PA}}{\overline{PB}} = -1.$$

**Bổ đề.** *Cho tam giác $ABC$. Điểm $M$ nằm trên đường thẳng $BC$. Xét vectơ $\vec{u} \parallel \overrightarrow{AM}$ thỏa mãn $\vec{u} = a\overrightarrow{AB} + b\overrightarrow{AC}$. Khi đó $\dfrac{\overline{MB}}{\overline{MC}} = \dfrac{-b}{a}$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/509/figures/hinh-10-ceva-bo-de.svg' | relative_url }}" alt="Hình minh họa Bổ đề biểu diễn vectơ u song song AM theo AB và AC">
<figcaption>Hình vẽ Bổ đề.</figcaption>
</figure>

**Chứng minh.** Dễ thấy với $M$ nằm trên $BC$ thì $\overrightarrow{AM} = \dfrac{\overline{MC}}{\overline{BC}}\overrightarrow{AB} - \dfrac{\overline{MB}}{\overline{BC}}\overrightarrow{AC}$. Do $\overrightarrow{AB}$ và $\overrightarrow{AC}$ là hai vectơ không cùng phương nên từ đó và từ giả thiết $\vec{u} \parallel \overrightarrow{AM},\; \vec{u} = a\overrightarrow{AB} + b\overrightarrow{AC}$ ta suy ra

$$\frac{a}{b} = \frac{\dfrac{\overline{MC}}{\overline{BC}}}{-\dfrac{\overline{MB}}{\overline{BC}}} \quad \text{hay} \quad \frac{\overline{MB}}{\overline{MC}} = \frac{-b}{a}.$$

*Nhận xét.* Bổ đề trên cho ta một cách tính tỉ lệ điểm $M$ chia cạnh $BC$ mà không cần vẽ điểm $M$. Việc cần làm là tìm một vectơ cùng phương với $\overrightarrow{AM}$ và biểu diễn nó theo $\overrightarrow{AB}$ và $\overrightarrow{AC}$.

**Thí dụ.** *Cho tam giác $ABC$. Điểm $P$ nằm trên cạnh $AB$ sao cho $PB = 2PA$, điểm $Q$ nằm trên đoạn thẳng $CP$ sao cho $CP = 3CQ$. Gọi $M$ là giao điểm của $AQ$ và $BC$. Tính tỉ số $\dfrac{MB}{MC}$.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/509/figures/hinh-11-ceva-thi-du.svg' | relative_url }}" alt="Hình vẽ Thí dụ tính tỉ số MB/MC qua vectơ AQ">
<figcaption>Hình vẽ Thí dụ.</figcaption>
</figure>

**Lời giải.** Dễ thấy:

$$\overrightarrow{AQ} = \frac{CQ}{CP}\overrightarrow{AP} + \frac{PQ}{PC}\overrightarrow{AC} = \frac{1}{3} \cdot \frac{1}{3}\overrightarrow{AB} + \frac{2}{3}\overrightarrow{AC} = \frac{1}{9}\overrightarrow{AB} + \frac{2}{3}\overrightarrow{AC}.$$

Do $\overrightarrow{AQ} \parallel \overrightarrow{AM}$ (vì $M$ thuộc $AQ$) nên theo bổ đề trên ta suy ra $\dfrac{\overline{MB}}{\overline{MC}} = -\dfrac{\frac{2}{3}}{\frac{1}{9}} = -6$, tức là $\dfrac{MB}{MC} = 6$.

## II. NỘI DUNG PHƯƠNG PHÁP

**Bài toán tổng quát.** *Chứng minh các đường thẳng $AM, BN, CP$ đồng quy.*

**Định hướng giải tổng quát.** Ta chọn ra trong 6 điểm $A, M, B, N, C, P$ ba điểm làm ba đỉnh của tam giác gốc, giả sử là $A, B, C$. Gọi $X, Y, Z$ lần lượt là giao điểm của $AM, BN, CP$ với $BC, CA, AB$ (ta chỉ gọi chứ không cần phải vẽ ra). Tiến hành các biểu diễn sau:

$$\overrightarrow{AM} = a\overrightarrow{AB} + b\overrightarrow{AC},\qquad \overrightarrow{BN} = c\overrightarrow{BC} + d\overrightarrow{BA},\qquad \overrightarrow{CP} = e\overrightarrow{CA} + f\overrightarrow{CB}.$$

Từ đó theo Bổ đề suy ra: $\dfrac{\overline{XB}}{\overline{XC}} = \dfrac{-b}{a},\; \dfrac{\overline{YC}}{\overline{YA}} = \dfrac{-d}{c},\; \dfrac{\overline{ZA}}{\overline{ZB}} = \dfrac{-f}{e}$. Cuối cùng chứng minh $\dfrac{-b}{a} \cdot \dfrac{-d}{c} \cdot \dfrac{-f}{e} = -1$ là ta có điều phải chứng minh.

## III. MỘT SỐ BÀI TOÁN MINH HỌA

**Bài 1.** *Cho tam giác $ABC$ có các điểm $M, N, P$ lần lượt thuộc các cạnh $BC, CA, AB$ sao cho $MC = 2MB,\; NC = 3NA,\; PA = 2PB$. Gọi $D, E$ lần lượt là trung điểm của $NP, PM$; $F$ là điểm trên đoạn thẳng $MN$ sao cho $FN = 3FM$. Chứng minh rằng $AD, BE, CF$ đồng quy.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/509/figures/hinh-12-ceva-bai1.svg' | relative_url }}" alt="Hình vẽ Bài 1 chứng minh AD, BE, CF đồng quy">
<figcaption>Hình vẽ Bài 1.</figcaption>
</figure>

**Lời giải.** Gọi $X, Y, Z$ lần lượt là giao điểm của $AD, BE, CF$ với $BC, CA, AB$. Ta có:

$$\overrightarrow{AD} = \frac{1}{2}\overrightarrow{AN} + \frac{1}{2}\overrightarrow{AP} = \frac{1}{2} \cdot \frac{1}{4}\overrightarrow{AC} + \frac{1}{2} \cdot \frac{2}{3}\overrightarrow{AB} = \frac{1}{8}\overrightarrow{AC} + \frac{1}{3}\overrightarrow{AB} \Rightarrow \frac{\overline{XB}}{\overline{XC}} = -\frac{\frac{1}{8}}{\frac{1}{3}} = -\frac{3}{8}.$$

$$\overrightarrow{BE} = \frac{1}{2}\overrightarrow{BM} + \frac{1}{2}\overrightarrow{BP} = \frac{1}{6}\overrightarrow{BC} + \frac{1}{6}\overrightarrow{BA} \Rightarrow \frac{\overline{YC}}{\overline{YA}} = -1.$$

$$\overrightarrow{CF} = \frac{1}{4}\overrightarrow{CN} + \frac{3}{4}\overrightarrow{CM} = \frac{3}{16}\overrightarrow{CA} + \frac{1}{2}\overrightarrow{CB} \Rightarrow \frac{\overline{ZA}}{\overline{ZB}} = -\frac{\frac{1}{2}}{\frac{3}{16}} = -\frac{8}{3}.$$

Vậy $\dfrac{\overline{XB}}{\overline{XC}} \cdot \dfrac{\overline{YC}}{\overline{YA}} \cdot \dfrac{\overline{ZA}}{\overline{ZB}} = -1$. Lại có $AD, BE, CF$ không thể đôi một song song nên suy ra chúng đồng quy.

**Bài 2.** *Cho tam giác $ABC$ và điểm $M$. Gọi $D, E, F$ lần lượt là các điểm đối xứng với $M$ qua trung điểm của các đoạn thẳng $BC, CA, AB$. Chứng minh rằng $AD, BE, CF$ đồng quy.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/509/figures/hinh-13-ceva-bai2.svg' | relative_url }}" alt="Hình vẽ Bài 2 chứng minh AD, BE, CF đồng quy với điểm đối xứng qua trung điểm cạnh">
<figcaption>Hình vẽ Bài 2.</figcaption>
</figure>

**Lời giải.** Với điểm $M$ và tam giác $ABC$, dễ thấy tồn tại $\alpha, \beta, \gamma$ sao cho $\alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} = \vec{0} \Rightarrow (\alpha + \beta + \gamma)\overrightarrow{AM} = \beta\overrightarrow{AB} + \gamma\overrightarrow{AC}$.

Gọi $I, J, K$ lần lượt là trung điểm của $BC, CA, AB$; $X, Y, Z$ lần lượt là giao điểm của $AD, BE, CF$ với $BC, CA, AB$. Ta có:

$$\overrightarrow{AD} = 2\overrightarrow{AI} - \overrightarrow{AM} = \overrightarrow{AB} + \overrightarrow{AC} - \frac{\beta}{\alpha + \beta + \gamma}\overrightarrow{AB} - \frac{\gamma}{\alpha + \beta + \gamma}\overrightarrow{AC} = \frac{\alpha + \gamma}{\alpha + \beta + \gamma}\overrightarrow{AB} + \frac{\alpha + \beta}{\alpha + \beta + \gamma}\overrightarrow{AC}.$$

Từ Bổ đề suy ra: $\dfrac{\overline{XB}}{\overline{XC}} = -\dfrac{\alpha + \beta}{\alpha + \gamma}$. Tương tự ta có $\dfrac{\overline{YC}}{\overline{YA}} = -\dfrac{\beta + \gamma}{\beta + \alpha}$ và $\dfrac{\overline{ZA}}{\overline{ZB}} = -\dfrac{\gamma + \alpha}{\gamma + \beta}$. Vì vậy tích ba tỉ số bằng $-1$, và $AD, BE, CF$ không đôi một song song nên chúng đồng quy (đpcm).

**Bài 3.** *Cho tam giác $ABC$ và điểm $T$ nằm trong tam giác. Gọi $M, N, P$ lần lượt là các giao điểm của $AT, BT, CT$ với các đoạn thẳng $BC, CA, AB$. Gọi $D, E, F, I, J, K$ tương ứng là trung điểm của $BC, CA, AB, NP, PM, MN$. Chứng minh rằng $DI, EJ, FK$ đồng quy.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/509/figures/hinh-14-ceva-bai3.svg' | relative_url }}" alt="Hình vẽ Bài 3 chứng minh DI, EJ, FK đồng quy">
<figcaption>Hình vẽ Bài 3.</figcaption>
</figure>

**Lời giải.** Ký hiệu $Ch_d \Delta(\vec{u})$ là phép chiếu vectơ $\vec{u}$ theo phương của đường thẳng $d$ lên đường thẳng $\Delta$. Do $T$ nằm trong tam giác nên tồn tại $\alpha, \beta, \gamma > 0$ sao cho $\vec{u} = \alpha\overrightarrow{TA} + \beta\overrightarrow{TB} + \gamma\overrightarrow{TC} = \vec{0}$.

$Ch_{BN} AC(\vec{u})$ cho ta $\alpha\overrightarrow{NA} + \gamma\overrightarrow{NC} = \vec{0}$, suy ra $\overrightarrow{NC} = \dfrac{\alpha}{\alpha + \gamma}\overrightarrow{AC}$ và $\overrightarrow{NA} = -\dfrac{\gamma}{\alpha + \gamma}\overrightarrow{AC}$. Tương tự $\overrightarrow{PB} = \dfrac{\alpha}{\alpha + \beta}\overrightarrow{AB}$ và $\overrightarrow{PA} = -\dfrac{\beta}{\alpha + \beta}\overrightarrow{AB}$.

Từ đó ta có $\overrightarrow{ND} = \dfrac{\alpha - \gamma}{2(\alpha + \gamma)}\overrightarrow{AC} + \dfrac{1}{2}\overrightarrow{AB}$ và $\overrightarrow{PD} = \dfrac{\alpha - \beta}{2(\alpha + \beta)}\overrightarrow{AB} + \dfrac{1}{2}\overrightarrow{AC}$. Do đó:

$$\overrightarrow{DI} = \frac{1}{2}\overrightarrow{DP} + \frac{1}{2}\overrightarrow{DN} = \frac{-\alpha}{2(\alpha + \beta)}\overrightarrow{AB} + \frac{-\alpha}{2(\alpha + \gamma)}\overrightarrow{AC} = \frac{\alpha}{\alpha + \beta}\overrightarrow{DE} + \frac{\alpha}{\alpha + \gamma}\overrightarrow{DF}.$$

Gọi $X, Y, Z$ lần lượt là giao điểm của $DI, EJ, FK$ với $EF, FD, DE$. Ta có $\dfrac{\overline{XE}}{\overline{XF}} = -\dfrac{\alpha + \beta}{\alpha + \gamma}$, tương tự $\dfrac{\overline{YF}}{\overline{YD}} = -\dfrac{\beta + \gamma}{\beta + \alpha}$ và $\dfrac{\overline{ZD}}{\overline{ZE}} = -\dfrac{\gamma + \alpha}{\gamma + \beta}$. Nhân theo vế ba đẳng thức và dùng định lý Ceva ta thu được đpcm.

**Bài 4.** *Cho hình bình hành $ABCD$. Lấy hai điểm $H, K$ bất kỳ lần lượt thuộc các cạnh $BC, CD$. Gọi $M, N, P$ lần lượt là trung điểm của $AH, HK, KA$. Chứng minh rằng $BM, CN, DP$ đồng quy.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/509/figures/hinh-15-ceva-bai4.svg' | relative_url }}" alt="Hình vẽ Bài 4 trên hình bình hành ABCD chứng minh BM, CN, DP đồng quy">
<figcaption>Hình vẽ Bài 4.</figcaption>
</figure>

**Lời giải.** Chọn $B, C, D$ là ba đỉnh của tam giác. Gọi $X, Y, Z$ lần lượt là giao điểm của $BM, CN, DP$ với $CD, DB, BC$. Ta có:

$$\overrightarrow{BM} = \frac{1}{2}\overrightarrow{BA} + \frac{1}{2}\overrightarrow{BH} = \frac{1}{2}\overrightarrow{BD} - \frac{1}{2}\frac{CH}{BC}\overrightarrow{BC} \Rightarrow \frac{\overline{XC}}{\overline{XD}} = \frac{BC}{CH}.$$

$$\overrightarrow{CN} = \frac{1}{2}\overrightarrow{CH} + \frac{1}{2}\overrightarrow{CK} = \frac{1}{2}\frac{CH}{CB}\overrightarrow{CB} + \frac{1}{2}\frac{CK}{CD}\overrightarrow{CD} \Rightarrow \frac{\overline{YD}}{\overline{YB}} = -\frac{CH}{CB} \cdot \frac{CD}{CK}.$$

$$\overrightarrow{DP} = \frac{1}{2}\overrightarrow{DA} + \frac{1}{2}\overrightarrow{DK} = \frac{1}{2}\overrightarrow{DB} - \frac{1}{2}\frac{CK}{DC}\overrightarrow{DC} \Rightarrow \frac{\overline{ZB}}{\overline{ZC}} = \frac{CK}{CD}.$$

Do đó $\dfrac{\overline{XC}}{\overline{XD}} \cdot \dfrac{\overline{YD}}{\overline{YB}} \cdot \dfrac{\overline{ZB}}{\overline{ZC}} = -1$. Theo định lý Ceva ta thu được đpcm.

**Bài 5.** *Cho tam giác $ABC$ và điểm $M$ nằm trong tam giác. $AM, BM, CM$ theo thứ tự cắt $BC, CA, AB$ tại $D, E, F$. Gọi $I, J, K$ lần lượt là điểm đối xứng với $M$ qua trung điểm của $EF, FD, DE$. Chứng minh rằng $AI, BJ, CK$ đồng quy.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/509/figures/hinh-16-ceva-bai5.svg' | relative_url }}" alt="Hình vẽ Bài 5 chứng minh AI, BJ, CK đồng quy">
<figcaption>Hình vẽ Bài 5.</figcaption>
</figure>

**Lời giải.** Tồn tại $\alpha, \beta, \gamma > 0$ sao cho $\vec{u} = \alpha\overrightarrow{MA} + \beta\overrightarrow{MB} + \gamma\overrightarrow{MC} = \vec{0}$. Chiếu lên $AC, AB$ ta được $\overrightarrow{AE} = \dfrac{\gamma}{\alpha + \gamma}\overrightarrow{AC}$ và $\overrightarrow{AF} = \dfrac{\beta}{\alpha + \beta}\overrightarrow{AB}$, đồng thời $(\alpha + \beta + \gamma)\overrightarrow{AM} = \beta\overrightarrow{AB} + \gamma\overrightarrow{AC}$. Gọi $G$ là trung điểm $EF$, ta có:

$$\overrightarrow{AI} = 2\overrightarrow{AG} - \overrightarrow{AM} = \overrightarrow{AE} + \overrightarrow{AF} - \overrightarrow{AM} = \frac{\gamma\beta}{(\alpha + \gamma)(\alpha + \beta + \gamma)}\overrightarrow{AC} + \frac{\beta\gamma}{(\alpha + \beta)(\alpha + \beta + \gamma)}\overrightarrow{AB}.$$

Theo Bổ đề suy ra $\dfrac{\overline{XB}}{\overline{XC}} = -\dfrac{\alpha + \beta}{\alpha + \gamma}$, tương tự cho hai tỉ số còn lại. Nhân theo vế và áp dụng định lý Ceva ta được đpcm.

**Bài 6.** *Cho tam giác $ABC$. Gọi $M, N, P$ lần lượt là trung điểm của $BC, CA, AB$; $I, J, K$ lần lượt là trung điểm của các đường phân giác xuất phát từ các đỉnh $A, B, C$ của tam giác. Chứng minh rằng $MI, NJ, PK$ đồng quy.*

<figure class="thtt-fig">
<img src="{{ '/public/thtt/509/figures/hinh-17-ceva-bai6.svg' | relative_url }}" alt="Hình vẽ Bài 6 chứng minh MI, NJ, PK đồng quy">
<figcaption>Hình vẽ Bài 6.</figcaption>
</figure>

**Lời giải.** Gọi $D, E, F$ thứ tự là chân đường phân giác vẽ từ các đỉnh $A, B, C$; $X, Y, Z$ theo thứ tự là giao điểm của $MI, NJ, PK$ với $NP, PM, MN$. Đặt $BC = a,\; CA = b,\; AB = c$, dễ thấy $\dfrac{BD}{BC} = \dfrac{c}{b + c}$. Với $M$ là trung điểm $BC$, $I$ là trung điểm $AD$ ta có:

$$\overrightarrow{MI} = \frac{1}{2}\overrightarrow{BD} + \frac{1}{2}\overrightarrow{CA} = \frac{c}{2(b + c)}\overrightarrow{BA} + \frac{b}{2(b + c)}\overrightarrow{CA} = \frac{c}{b + c}\overrightarrow{MN} + \frac{b}{b + c}\overrightarrow{MP}.$$

Từ Bổ đề suy ra $\dfrac{\overline{XN}}{\overline{XP}} = \dfrac{-b}{c}$. Tương tự $\dfrac{\overline{YP}}{\overline{YM}} = \dfrac{-c}{a},\; \dfrac{\overline{ZM}}{\overline{ZN}} = \dfrac{-a}{b}$. Từ đây ta dễ dàng suy ra điều phải chứng minh.

## IV. BÀI TẬP TỰ GIẢI

1. Cho tam giác $ABC$ và điểm $M$ nằm trong tam giác. Đường thẳng qua $M$ song song với $BC$ cắt $AB, AC$ theo thứ tự tại $C'', B'$. Đường thẳng qua $M$ song song với $CA$ cắt $BC, BA$ theo thứ tự tại $A'', C'$. Đường thẳng qua $M$ song song với $AB$ cắt $CA, CB$ theo thứ tự tại $B'', A'$. Dựng các hình bình hành $MA'A'''A'',\; MB'B'''B'',\; MC'C'''C''$. Chứng minh rằng $AA''', BB''', CC'''$ đồng quy.
2. Cho tam giác $ABC$ ngoại tiếp đường tròn $(I)$. Các đoạn thẳng $AI, BI, CI$ theo thứ tự cắt $(I)$ tại $M, N, P$. Gọi $D, E, F$ theo thứ tự là trung điểm của $BC, CA, AB$. Chứng minh rằng $MD, NE, PF$ đồng quy.
3. Cho tam giác $ABC$ ngoại tiếp đường tròn $(I)$. $(I)$ tiếp xúc với $BC, CA, AB$ theo thứ tự tại $X, Y, Z$. Đặt $M = BY \cap XZ,\; N = CZ \cap XY$. Gọi $E, F$ thứ tự là trung điểm của $MY, NZ$. Chứng minh rằng $AI, YF, ZE$ đồng quy.
4. Cho tam giác $ABC$ và điểm $T$ nằm trong tam giác. $AT, BT, CT$ cắt $BC, CA, AB$ theo thứ tự tại $D, E, F$. $M, N, P$ lần lượt là trung điểm của $EF, FD, DE$. $MT, NT, PT$ lần lượt cắt $BC, CA, AB$ tại $I, J, K$. Chứng minh rằng $AI, BJ, CK$ đồng quy.
5. Chứng minh rằng các đường đối trung của một tam giác đồng quy tại một điểm gọi là điểm Lemoine của tam giác đó. (Đường đối trung xuất phát từ một đỉnh của tam giác là đường thẳng đối xứng với đường phân giác tại đỉnh đó qua đường trung tuyến qua đỉnh đó của tam giác).
