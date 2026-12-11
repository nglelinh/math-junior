---
layout: thtt_article
title: "Thử nhìn bằng con mắt đồng dạng"
slug: "02-thu-nhin-bang-con-mat-dong-dang"
section: "Dành cho các bạn Trung học cơ sở"
author: "Nguyễn Khánh Nguyên"
issue: 200
month: "2"
year: 1994
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/200/02-thu-nhin-bang-con-mat-dong-dang/
---

Sáng tạo toán học — đó là một trong những nhiệm vụ hàng đầu của người làm toán. Nhưng sáng tạo toán học là một việc làm không dễ và có nhiều con đường khác nhau để thực hiện điều đó.

Ở đây tôi muốn trao đổi với các bạn trẻ một cách nhìn để bước đầu tập dượt sáng tạo. Tôi xin bắt đầu bằng một bài toán quen thuộc.

### Bài toán 1

Trên hai cạnh góc vuông $AB$ và $AC$ của tam giác vuông cân $ABC$ lấy các điểm $D$ và $E$ tương ứng sao cho $AD = AE$. Nối $BE$, từ $A$ và $D$ vẽ các đường vuông góc với $BE$ cắt cạnh $BC$ theo thứ tự tại $H$ và $K$. Chứng minh rằng $CH = HK$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/200/figures/fig-01-dong-dang-h1.svg' | relative_url }}" alt="Hình 1 — Tam giác vuông cân ABC với AD = AE và các đường vuông góc với BE">
  <figcaption>Hình 1</figcaption>
</figure>

Một trong những cách giải đơn giản của bài toán là: Kéo dài $DK$ cắt đường thẳng $AC$ tại $F$, ta chứng minh được (H.1):

$$\triangle ABE = \triangle AFD \text{ (g.c.g)} \Rightarrow AF = AB = AC,$$

mà $AH \parallel FK$ nên $CH = HK$ (đpcm).

Bây giờ ta hãy để ý đến quan hệ của các đoạn thẳng trong bài toán:

$$\begin{cases} AB = AC \\ AD = AE \end{cases} \Rightarrow HC = HK \quad \text{hay} \quad \frac{AB}{AC} = \frac{AD}{AE} = 1 \Rightarrow \frac{HC}{HK} = 1.$$

Từ đó ta nảy ra một suy nghĩ:

- Nếu $\dfrac{AB}{AC} = \dfrac{AD}{AE} = k$ thì $\dfrac{HC}{HK}$ bằng bao nhiêu? (a)
- hoặc: Nếu $\dfrac{AB}{AC} = \dfrac{AE}{AD} = k$ thì $\dfrac{HC}{HK}$ bằng bao nhiêu? (b)

Do đó ta có các bài toán sau:

**Bài toán 1a:** Trên hai cạnh góc vuông $AB$ và $AC$ của tam giác vuông $ABC$ lấy các điểm $D$ và $E$ tương ứng sao cho $\dfrac{AD}{AE} = \dfrac{AB}{AC} = k$ ($k > 0$). Nối $BE$, từ $A$ và $D$ vẽ các đường vuông góc với $BE$ cắt cạnh $BC$ lần lượt tại $H$ và $K$. Tính tỷ số $\dfrac{HK}{HC}$ (theo $k$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/200/figures/fig-02-dong-dang-h2.svg' | relative_url }}" alt="Hình 2 — Bài toán 1a với tỷ số AD/AE = AB/AC = k">
  <figcaption>Hình 2</figcaption>
</figure>

Tương tự cách giải bài toán 1, ta cũng kéo dài $DK$ cắt đường thẳng $AC$ tại $F$. Dễ thấy (H.2):

$$\triangle AFD \sim \triangle ABE \Rightarrow \frac{AF}{AB} = \frac{AD}{AE} = k \Rightarrow \frac{AF}{AC} = \frac{AF}{AB} \cdot \frac{AB}{AC} = k^2 \quad \text{hay} \quad \frac{HK}{HC} = k^2.$$

**Bài toán 1b:** Như bài toán 1a, chỉ thay giả thiết bằng $\dfrac{AE}{AD} = \dfrac{AB}{AC} = k$.

Ở bài này (các bạn tự vẽ hình) giải tương tự bài 1a, ta cũng có:

$$\triangle AFD \sim \triangle ABE \Rightarrow \frac{AF}{AB} = \frac{AD}{AE} = \frac{AC}{AB} \Rightarrow AF = AC,$$

mà $AH \parallel FK$ nên $HK = HC$ hay $\dfrac{HK}{HC} = 1$.

*Như vậy bằng cách thay đổi một chút suy nghĩ: Coi hai đoạn thẳng bằng nhau là 2 đoạn thẳng có tỉ số bằng 1, chúng ta đã tự tìm được 2 bài toán thú vị mà bài toán 1 chỉ là một trường hợp đặc biệt.*

Bây giờ ta tiếp tục cách suy nghĩ đó vào bài toán sau:

### Bài toán 2

Trên hai cạnh $AB$ và $BC$ của hình vuông $ABCD$ lấy 2 điểm $P$ và $Q$ tương ứng sao cho $BP = BQ$. Nối $CP$, hạ $BH \perp CP$. Chứng minh rằng $\widehat{DHQ} = 1\text{v}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/200/figures/fig-03-dong-dang-h3.svg' | relative_url }}" alt="Hình 3 — Hình vuông ABCD với BP = BQ và BH vuông góc CP">
  <figcaption>Hình 3</figcaption>
</figure>

Việc chứng minh bài toán không khó, chỉ cần để ý $\triangle DHC \sim \triangle QHB \Rightarrow \widehat{DHC} = \widehat{QHB}$, do đó $\widehat{DHQ} = \widehat{CHB} = 1\text{v}$ (H.3).

Đến đây lập tức các bạn thấy ngay dễ dàng đề xuất bài toán sau:

**Bài toán 2a:** Trên 2 cạnh $AB$ và $BC$ của hình chữ nhật $ABCD$ tùy ý lấy các điểm $P$ và $Q$ tương ứng sao cho: $\dfrac{BP}{BQ} = \dfrac{BC}{BA}$. Nối $CP$, hạ $BH \perp CP$. Tính góc $\widehat{DHQ}$.

Tương tự lời giải bài toán 2, các bạn có thể tự vẽ hình và chứng minh được trong trường hợp này ta cũng có $\widehat{DHQ} = 1\text{v}$.

Trường hợp $\dfrac{BP}{BQ} = \dfrac{BA}{BC}$ các bạn thử tự nghĩ xem!

*Ở các bài toán trên chủ yếu ta đã chuyển quan hệ bằng nhau của hai đoạn thẳng về việc xét tỷ số độ dài của chúng. Còn đối với các hình khác (tam giác, tứ giác...) thì thế nào? Ta hãy vận dụng suy nghĩ trên vào bài toán sau (đã ra trong kỳ thi vô địch toán quốc tế lần thứ nhất – 1959):*

### Bài toán 3

Trên đoạn $AB$ cho trước lấy điểm $M$ bất kỳ. Về một phía của $AB$ vẽ các hình vuông $AMCD$ và $MBEF$. Vẽ các đường tròn ngoại tiếp của hai hình vuông, cắt nhau tại điểm thứ hai $N$. Chứng minh rằng:

a) Các đường thẳng $AF$ và $BC$ cùng đi qua $N$.

b) Khi $M$ chuyển động trên cạnh $AB$ thì đường thẳng $MN$ đi qua một điểm cố định $S$.

Vì bài toán rất quen thuộc, nên phần lời giải tôi không trình bày riêng, mà chỉ đi vào trọng tâm của vấn đề: Coi hai hình vuông là hai hình chữ nhật đồng dạng có tỉ lệ 2 kích thước là một hằng số (các tình huống khác các bạn có thể tự nghĩ lấy), ta có bài toán sau:

**Bài toán 3a:** Trên đoạn $AB$ cho trước lấy điểm $M$ bất kỳ. Về một phía của $AB$ ta vẽ các hình chữ nhật $AMCD$ và $MBEF$ sao cho $\dfrac{AM}{MC} = \dfrac{MF}{MB} = k$ (với $k$ là số dương cho trước). Vẽ các đường tròn ngoại tiếp của hai hình chữ nhật cắt nhau tại điểm thứ hai $N$. Chứng minh rằng:

a) Các đường thẳng $AF$ và $BC$ cùng đi qua $N$.

b) Khi $M$ chuyển động trên đoạn $AB$ thì đường thẳng $MN$ đi qua một điểm cố định $S$.

Hướng giải quyết của bài toán này (cũng là của bài toán 3) như sau (H.4):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/200/figures/fig-04-dong-dang-h4.svg' | relative_url }}" alt="Hình 4 — Hai hình chữ nhật đồng dạng AMCD và MBEF trên đoạn AB">
  <figcaption>Hình 4</figcaption>
</figure>

a) Trước hết ta thấy $AN \perp BN$ vì:

$$\widehat{ANM} = \widehat{ACM}, \quad \widehat{MNB} = \widehat{MFB},$$

mà $\triangle AMC \sim \triangle MFB$ nên $\widehat{ACM} + \widehat{MFB} = 90^\circ \Rightarrow \widehat{ANM} + \widehat{MNB} = 90^\circ$, hay $\widehat{ANB} = 90^\circ$.

Mặt khác $\widehat{ANC} = 90^\circ \Rightarrow 3$ điểm $C, N, B$ thẳng hàng.

Lại có $\widehat{ANC} = \widehat{FNB} = 90^\circ \Rightarrow 2$ tia $NA$ và $NF$ trùng nhau, hay 3 điểm $A, F, N$ thẳng hàng.

b) Dễ thấy khi $M$ chuyển động trên đoạn $AB$ thì $N$ chuyển động trên nửa đường tròn cố định đường kính $AB$. Mà góc $\widehat{ANM} = \widehat{ACM}$ không đổi ($\tan \widehat{ACM} = \dfrac{AM}{MC} = k$), nên đường thẳng $MN$ đi qua điểm cố định $S$ trên nửa đường tròn đường kính $AB$ còn lại.

*Cuối cùng chúc các bạn thu được nhiều kết quả thú vị trong học toán bằng những cách nhìn khác nhau.*
