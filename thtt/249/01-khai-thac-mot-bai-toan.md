---
layout: thtt_article
title: "Khai thác một bài toán"
slug: "01-khai-thac-mot-bai-toan"
section: "Dành cho các bạn Trung học cơ sở"
author: "Đàm Hiếu Chiến (THCS Trưng Vương - Hà Nội)"
issue: 249
month: "03"
year: 1998
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/249/01-khai-thac-mot-bai-toan/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/249/photos/danh-cho-thcs.webp' | relative_url }}" alt="Dành cho các bạn Trung học cơ sở — THTT Số 249">
</figure>

Để có thể phát triển khả năng tư duy và sáng tạo trong việc học toán và giải toán, thì việc tìm ra kết quả của một bài toán chưa có thể coi là kết thúc được, mà cần phải tiến hành khai thác, "mổ xẻ" và phân tích bài toán đó.

Nhưng khai thác một bài toán như thế nào lại là một vấn đề. Chúng ta có thể bắt đầu từ một bài toán sau:

> *Từ một điểm $M$ thuộc đáy $BC$ của tam giác cân $ABC$, vẽ $ME, MF$ vuông góc với $AB, AC$ ($E \in AB, F \in AC$). Chứng minh rằng: $ME + MF = \text{const}$.*

## A) Vài cách giải tóm tắt của bài toán trên

Để chứng minh $ME + MF = \text{const}$, ta có thể theo hai hướng giải như sau:

### 1. Hướng giải thứ nhất (Đặc biệt hóa)

- Chọn $M$ là trung điểm $BC$, ta không có được một kết luận gì thêm *(h. 1)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/249/figures/fig-01-hinh-1.svg' | relative_url }}" alt="Hình 1: Tam giác cân ABC với M là trung điểm BC">
  <figcaption>Hình 1</figcaption>
</figure>

- Chọn $M$ trùng với $B$ (hoặc trùng với $C$):
$$M \equiv B \Rightarrow \begin{cases} ME \perp AB \Rightarrow ME = 0 \\ MF \perp AC \Rightarrow MF = BH \end{cases}$$
($BH$ là đường cao vẽ từ $B$ của $\triangle ABC$). Ta có $ME + MF = BH$ *(h. 2)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/249/figures/fig-01-hinh-2.svg' | relative_url }}" alt="Hình 2: Trường hợp đặc biệt M trùng B, MF = BH">
  <figcaption>Hình 2</figcaption>
</figure>

Tương tự, nếu $M \equiv C$ thì $ME = CK$ và $MF = 0$ ($CK$ là đường cao vẽ từ $C$ của $\triangle ABC$) và ta có $ME + MF = CK$.

Trong tam giác cân $ABC$ đỉnh $A$, thì $BH = CK$, và từ đó ta có thể dự đoán $ME + MF = BH$ (mà với một tam giác cho trước thì đường cao $BH = \text{const}$). Ta có các cách giải như sau:

#### a) Cách giải một (C1) *(h. 3)*
Vẽ đường cao $BH$ và vẽ $MI \perp BH$.
Ta có $\triangle BME = \triangle MBI \Rightarrow ME = BI$.
Suy ra:
$$ME + MF = BI + IH = BH = \text{const} \quad (\text{đpcm}).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/249/figures/fig-01-hinh-3.svg' | relative_url }}" alt="Hình 3: Cách giải C1 và C2 bằng đường cao BH, MI và BJ">
  <figcaption>Hình 3</figcaption>
</figure>

#### b) Cách giải hai (C2) *(h. 3)*
Vẽ đường cao $BH$ và vẽ $BJ \perp$ tia $FM$.
Ta có $\triangle BME = \triangle BMJ \Rightarrow ME = MJ$.
Suy ra:
$$ME + MF = MJ + MF = JF = BH = \text{const}.$$

#### c) Cách giải ba (C3) *(h. 1)*
Vẽ đường cao $BH$ và nối $AM$. Ta có:
$$S_{\triangle MAB} + S_{\triangle MAC} = S_{\triangle ABC}$$
$$\Rightarrow ME \cdot AB + MF \cdot AC = BH \cdot AC$$
$$\Rightarrow ME + MF = BH = \text{const} \quad (\text{do } AB = AC).$$

### 2. Hướng giải thứ hai

#### Cách giải bốn *(h. 4)*
Vẽ $MI \perp M'E'$, $M'I' \perp MF$.
Ta có $\triangle MIM' = \triangle M'I'M \Rightarrow MI' = M'I$ (chính xác hơn: $\triangle MIM'$ và $\triangle M'I'M$ bằng nhau nên $MI = M'I'$ và $M'I = MI'$). Do đó:
$$ME + MF = E'I + MI' + I'F,$$
$$M'E' + M'F' = E'I + M'I + I'F.$$
Từ đó suy ra $ME + MF = M'E' + M'F'$.
Do $M$ và $M'$ là hai điểm bất kì thuộc $BC$, nên ta kết luận được $ME + MF = \text{const}$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/249/figures/fig-01-hinh-4.svg' | relative_url }}" alt="Hình 4: Cách giải bốn so sánh hai điểm M và M' bất kì trên BC">
  <figcaption>Hình 4</figcaption>
</figure>

Bây giờ, ta chuyển sang trọng tâm của vấn đề là **Khai thác bài toán trên như thế nào?**

## B) Khai thác bài toán trên

Trước hết, ta viết lại giả thiết của bài toán như sau:
$$\begin{aligned}
& M \in BC && (1) \\
& \triangle ABC \; (AB = AC) && (2) \\
& ME \perp AB,\; MF \perp AC && (3)
\end{aligned}$$

Để khai thác bài toán trên, ta có thể tiến hành phân tích, "mổ xẻ" và biến đổi các giả thiết và kết luận.

### 1. Khai thác kết luận

- Theo cách giải (C1), khi chứng minh $\triangle BME = \triangle MBI$ ta còn có được: $BE = MI \Rightarrow BE = HF$ ($= MI$).
- Do đó:
$$AE + AF = (AB - BE) + (AH + HF) = AB + AH = \text{const},$$
tức là $ME + EA + AF + FM = \text{const}$, hay chu vi tứ giác $AEMF$ là không đổi.
Vậy, kết luận có thể thay bằng (chứng minh) chu vi tứ giác $AEMF$ không đổi.
- Mặt khác, cũng từ cách giải (C1) ta có:
$$|AE - CF| = |(AB - BE) - (AC - AF)| = |AF - BE| = |AF - HF| = AH = \text{const}.$$
- Từ đó ta có thể kết luận:
$$\left.\begin{array}{l}
M \in BC \\
\triangle ABC \; (AB = AC) \\
ME \perp AB,\; MF \perp AC
\end{array}\right\} \Rightarrow \begin{array}{l}
1)\; \text{Chu vi tứ giác } AEMF \text{ không đổi} \\
2)\; |AE - CF| = \text{const.}
\end{array}$$

### 2. Thay đổi giả thiết (1)

- Giữ nguyên giả thiết (2) và (3). Kiểm tra kết luận.
- Giả thiết (1) được thay như thế nào? Ta bỏ dữ kiện $M \in BC$ và thay bằng $M \notin BC$. Để không phức tạp hóa vấn đề, ta xét hai khả năng:
  1) $M \in (BC)$ nhưng $M \notin [BC]$ (tức là $M \in$ tia đối tia $BC$ hoặc tia đối tia $CB$).
  2) $M \in \triangle ABC$.
- Trong phạm vi của vấn đề, ta chỉ xét khả năng 1 *(h. 5)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/249/figures/fig-01-hinh-5.svg' | relative_url }}" alt="Hình 5: M thuộc tia đối tia BC, hiệu MF - ME = BH">
  <figcaption>Hình 5</figcaption>
</figure>

$M \in$ tia đối tia $BC$ (chẳng hạn) ta thấy ngay kết luận không còn đúng nữa. $M$ càng dời xa thì tổng $ME + MF$ càng lớn.
Theo cách giải (C2), vẽ $BJ \perp MF$ ta được $MJ = ME$ và $JF = BH$. Hay $MF - ME = MF - MJ = BH = \text{const}$.
Nếu lấy $M \in$ tia đối tia $CB$, ta cũng có kết quả $ME - MF = \text{const}$.

- Và ta có kết luận:
$$M \in \text{đường thẳng } BC,\; M \notin \text{đoạn } BC,\; \triangle ABC \; (AB = AC),\; ME \perp AB,\; MF \perp AC \Rightarrow |ME - MF| = \text{const}.$$

### 3. Thay đổi giả thiết (2)

- Giữ nguyên giả thiết (1) và (3). Kiểm tra kết luận.
- Giả thiết (2) được thay như thế nào? Ta bỏ dữ kiện $\triangle ABC$ cân đỉnh $A$. Để không phức tạp hóa vấn đề, ta chỉ xét hai khả năng:
  1) Đặc biệt hóa giả thiết (2), ta có $\triangle ABC$ đều.
  2) Tổng quát hóa giả thiết (2), ta có $\triangle ABC$ không cân.
- Trong phạm vi của vấn đề, ta chỉ xét khả năng 2 *(h. 6)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/249/figures/fig-01-hinh-6.svg' | relative_url }}" alt="Hình 6: Tam giác ABC không cân (AB > AC) với bất đẳng thức kép CK <= ME + MF <= BH">
  <figcaption>Hình 6</figcaption>
</figure>

Xét $\triangle ABC$ không cân (giả sử $AB > AC$). Theo cách giải (C1) vẽ $MI \perp BH$ ta được $MF = IH$, ta còn phải so sánh $ME$ với $BI$.
Dễ dàng chỉ ra được:
$$AB > AC \Rightarrow \widehat{B} < \widehat{C} \Rightarrow \widehat{B} < \widehat{M} \Rightarrow BN > NM \Rightarrow ME < BI$$
(chúng ta đã đề cập đến định lí "Trong một tam giác, đường cao thuộc cạnh lớn nhỏ thua đường cao thuộc cạnh nhỏ").
Khi $M \equiv B$ thì $ME + MF = BH$, hay $ME + MF \le BH$.
Tương tự cũng có $ME + MF \ge CK$ ($BH$ và $CK$ là đường cao của $\triangle ABC$ vẽ từ $B$ và $C$, cũng dễ dàng ta thấy được $AB > AC \Rightarrow CK < BH$).
Ta có bất đẳng thức kép:
$$CK \le ME + MF \le BH.$$

- Và ta có bài toán:
$$\left.\begin{array}{l}
M \in BC \\
\triangle ABC:\; AB > AC \\
ME \perp AB,\; MF \perp AC
\end{array}\right\} \Rightarrow CK \le ME + MF \le BH$$
($BH, CK$ là đường cao của $\triangle ABC$ vẽ từ $B, C$), từ đó có thể đề xuất bài toán: Tìm $M \in BC$ sao cho $(ME + MF)_{\max}$ hoặc $(ME + MF)_{\min}$.

### 4. Thay đổi giả thiết (3)

- Giữ nguyên giả thiết (1) và (2). Kiểm tra kết luận.
- Thay giả thiết (3) như thế nào? Ta bỏ dữ kiện $ME \perp AB, MF \perp AC$ và thay bằng một dữ kiện tương đương $ME \parallel AC, MF \parallel AB$ *(h. 7)*.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/249/figures/fig-01-hinh-7.svg' | relative_url }}" alt="Hình 7: Thay giả thiết vuông góc bằng song song ME // AC, MF // AB">
  <figcaption>Hình 7</figcaption>
</figure>

Dễ dàng chứng minh được tứ giác $AEMF$ là hình bình hành, nên $ME = AF$. Cũng như $\triangle FMC$ cân nên $MF = FC$.
Suy ra:
$$ME + MF = AF + FC = AC = \text{const}.$$

- Từ đó ta có được bài toán:
$$\left.\begin{array}{l}
M \in BC \\
\triangle ABC \; (AB = AC) \\
ME \parallel AC,\; MF \parallel AB
\end{array}\right\} \Rightarrow ME + MF = \text{const}.$$
Ta cũng nhận thấy:
- Chu vi tứ giác $AEMF$ không đổi.
- $|AE - CF| = |AE - MF| = 0 = \text{const}$.

## C) Nhận xét việc khai thác các giả thiết (1), (2) và (3)

Chỉ riêng việc thay đổi giả thiết (3), thay $ME \perp AB, MF \perp AC$ bằng $ME \parallel AC, MF \parallel AB$ là kết luận của bài toán là không thay đổi $ME + MF = \text{const}$. Như vậy, ta có hai bài toán sau tương đương nhau:

- **Bài 1.** $M \in BC,\; \triangle ABC \; (AB = AC),\; ME \perp AB,\; MF \perp AC \Rightarrow ME + MF = \text{const}$.
- **Bài 2.** $M \in BC,\; \triangle ABC \; (AB = AC),\; ME \parallel AC,\; MF \parallel AB \Rightarrow ME + MF = \text{const}$.

Do bài 1 và bài 2 tương đương nhau, nên ta có thể đổi vị trí của bài 2 cho bài 1 (bài toán xuất phát) và như vậy ta lại có một mô hình khai thác bài toán theo trình tự như trên. (Phần này được coi như là một bài tập dưới dạng một chuyên đề).

Trong quá trình khai thác giả thiết (1), giả thiết (2) ta đều dành phần "đất trống" để có thể tiếp tục giải quyết, đó là:
- Trường hợp đặc biệt hóa giả thiết (2), ta có $\triangle ABC$ đều.
- Trường hợp tổng quát hóa giả thiết (1), ta lấy vị trí của điểm $M \in \triangle ABC$.

Cơ sở lí luận của phương pháp khai thác một bài toán như trên là ở chỗ: thay đổi dữ kiện của giả thiết bằng phương pháp đặc biệt hóa, tổng quát hóa và phương pháp tương tự.
