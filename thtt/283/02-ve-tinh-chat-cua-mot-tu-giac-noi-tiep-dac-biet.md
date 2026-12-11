---
layout: thtt_article
title: "Về tính chất của một tứ giác nội tiếp đặc biệt"
slug: "02-ve-tinh-chat-cua-mot-tu-giac-noi-tiep-dac-biet"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Khánh Nguyên (GV trường THCS Hồng Bàng – Hải Phòng)"
issue: 283
month: "01"
year: 2001
magazine_pages: "2–3"
pages: "2–3"
lang: vi
permalink: /thtt/283/02-ve-tinh-chat-cua-mot-tu-giac-noi-tiep-dac-biet/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/283/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho các bạn Trung học cơ sở">
</figure>

Trong các tứ giác nội tiếp có một tứ giác đặc biệt. Ta hãy xét bài toán sau:

**Bài toán 1.** *Từ một điểm $M$ ngoài đường tròn vẽ các tiếp tuyến $MB, MD$ và cát tuyến $MAC$ đến đường tròn. Chứng minh rằng $AB \cdot CD = AD \cdot BC$.*

**Chứng minh:** (h.1)

Dễ thấy $\triangle MAB \backsim \triangle MBC$ nên $\dfrac{AB}{BC} = \dfrac{MA}{MB}$.

Tương tự $\dfrac{DA}{DC} = \dfrac{MA}{MD}$, mà $MB = MD$ nên
$$\frac{AB}{BC} = \frac{DA}{DC} \implies AB \cdot CD = AD \cdot BC \quad (\text{đpcm}).$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/283/figures/fig-02-h1.svg' | relative_url }}" alt="Hình 1 — Tiếp tuyến MB, MD và cát tuyến MAC">
  <figcaption>Hình 1</figcaption>
</figure>

Tứ giác nội tiếp $ABCD$ có tính chất đặc biệt là tích các cạnh đối bằng nhau.

Đảo lại:

**Bài toán 2.** *Giả sử tứ giác $ABCD$ nội tiếp trong đường tròn và $AB \cdot CD = BC \cdot AD$, khi đó các tiếp tuyến tại $B$ và $D$ hoặc cắt nhau trên đường thẳng $AC$, hoặc song song.*

*(Lưu ý: Trong bản in ghi nhầm là "tại $B$ và $C$", nhưng phần chứng minh xét đúng các tiếp tuyến tại $B$ và $D$.)*

**Chứng minh:**

- Nếu $BD$ là đường kính của đường tròn thì các tiếp tuyến tại $B$ và $D$ sẽ song song với nhau và song song với $AC$ (vì $\triangle ABD$ và $\triangle BCD$ vuông ở $A$ và $C$, hơn nữa $\dfrac{AB}{AD} = \dfrac{CB}{CD}$).
- Giả sử $BD$ không là đường kính và giả sử các tiếp tuyến tại $B$ và $D$ lần lượt cắt tia $CA$ tại $M$ và $N$ (h.2). Khi đó từ $\triangle MAB \backsim \triangle MBC$:
$$\frac{AB}{BC} = \frac{MA}{MB} = \frac{MB}{MC} \implies \frac{AB^2}{BC^2} = \frac{MA}{MC}. \qquad (1)$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/283/figures/fig-02-h2.svg' | relative_url }}" alt="Hình 2 — Tiếp tuyến tại B và D cắt tia CA tại M và N">
  <figcaption>Hình 2</figcaption>
</figure>

Hoàn toàn tương tự:
$$\frac{AD^2}{DC^2} = \frac{NA}{NC}. \qquad (2)$$

Do $\dfrac{AB}{BC} = \dfrac{AD}{DC}$ nên từ (1) và (2) ta có
$$\frac{MA}{MC} = \frac{NA}{NC} \implies \frac{MA}{MC - MA} = \frac{NA}{NC - NA} \implies \frac{MA}{AC} = \frac{NA}{AC} \implies MA = NA$$
hay $M$ trùng $N$ (đpcm).

Vận dụng kết quả $2$ bài tập trên ta có thể giải một số bài toán thú vị sau đây.

**Bài toán 3.** *Từ điểm $A$ ngoài đường tròn vẽ các tiếp tuyến $AM, AN$ và cát tuyến $AKL$ đến đường tròn. Vẽ đường thẳng $d$ bất kì song song với $AM$. Giả sử $d$ cắt các đường thẳng $KM$ và $LM$ tại $P$ và $Q$ tương ứng. Chứng minh rằng đường thẳng $MN$ đi qua trung điểm đoạn $PQ$.*

**Chứng minh:**

Sẽ không ảnh hưởng đến kết quả bài toán khi cho đường thẳng $d$ đi qua $N$ (h.3). Lúc đó:
$$\triangle MNP \backsim \triangle MKN \implies \frac{PN}{NM} = \frac{NK}{KM}, \qquad (1)$$
$$\triangle MNQ \backsim \triangle MLN \implies \frac{QN}{NM} = \frac{NL}{LM}. \qquad (2)$$

Mà theo bài toán 1 ta có
$$\frac{NK}{KM} = \frac{NL}{LM}. \qquad (3)$$

Từ (1), (2), (3) có $\dfrac{PN}{NM} = \dfrac{QN}{NM}$ hay $PN = QN$ (đpcm).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/283/figures/fig-02-h3.svg' | relative_url }}" alt="Hình 3 — Đường thẳng d song song với AM cắt KM, LM tại P, Q">
  <figcaption>Hình 3</figcaption>
</figure>

**Bài toán 4.** *Cho $\triangle ABC$ nội tiếp trong đường tròn tâm $O$, các tiếp tuyến tại $B$ và $C$ cắt nhau tại $N$. Vẽ dây $AM$ song song với $BC$. $MN$ cắt đường tròn lần nữa tại $P$. Chứng minh rằng đường thẳng $PA$ đi qua trung điểm của $BC$.*

**Chứng minh:**

*Cách 1.* Giả sử $D$ là trung điểm của $BC$ và $AD$ cắt đường tròn tâm $O$ tại $K$. Ta sẽ chứng minh các tiếp tuyến tại $B$ và $C$ cắt nhau trên đường thẳng $MK$, lúc đó $K$ trùng với $P$. Xét tứ giác $BMCK$. Khi đó ta có:
$$\frac{CM}{CK} = \frac{AB}{CK} = \frac{DB}{DK} = \frac{CD}{DK} = \frac{AC}{BK} = \frac{BM}{BK}$$
suy ra $CM \cdot BK = BM \cdot CK$.

Theo kết quả bài toán 2 ta có điều phải chứng minh.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/283/figures/fig-02-h4.svg' | relative_url }}" alt="Hình 4 — Đường thẳng PA đi qua trung điểm D của BC">
  <figcaption>Hình 4</figcaption>
</figure>

*Cách 2.* Giả sử $AK$ cắt $BC$ tại $D$. Theo kết quả bài toán 1 ta có:
$$\frac{CK}{CM} = \frac{BK}{BM} \iff \frac{CK}{AB} = \frac{BK}{AC} \iff \frac{DK}{DB} = \frac{DK}{DC} \iff DB = DC \quad (\text{đpcm}).$$

Tất cả lí do để xảy ra các đẳng thức trong lời giải các bạn có thể tự giải thích đơn giản!

Để kết thúc cho một tính chất đẹp của một tứ giác nội tiếp đặc biệt, xin mời các bạn hãy giải bài toán sau đây:

**Bài toán 5.** *Cho hai đường tròn $(O_1)$ và $(O_2)$ cắt nhau tại $A$ và $B$. Từ một điểm $C$ trên đường thẳng $AB$ và nằm ngoài hai đường tròn vẽ hai tiếp tuyến $CM, CN$ với đường tròn $(O_1)$. Vẽ các đường thẳng $AM, AN$ cắt đường tròn $(O_2)$ lần nữa tại $P$ và $Q$ tương ứng. Chứng minh rằng đường thẳng $MN$ đi qua trung điểm của $PQ$.*
