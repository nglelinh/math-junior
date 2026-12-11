---
layout: thtt_article
title: "Về cách xác định góc phẳng nhị diện của hình chóp"
slug: "06-ve-cach-xac-dinh-goc-phang-nhi-dien-cua-hinh-chop"
section: "Chuẩn bị thi vào Đại học"
author: "Hồ Quang Vinh (Hà Nội)"
issue: 332
month: "02"
year: 2005
magazine_pages: "6–8"
pages: "6–8"
lang: vi
permalink: /thtt/332/06-ve-cach-xac-dinh-goc-phang-nhi-dien-cua-hinh-chop/
---

Nhị diện là một khái niệm cơ bản của hình học không gian, đặc trưng của nó là góc phẳng nhị diện. Phần bài tập có liên quan đến khái niệm này khá đa dạng, phong phú, đặc biệt là các bài toán xác định, tính số đo góc phẳng nhị diện tạo bởi hai mặt phẳng. Từ dạng toán cơ bản này có thể giải quyết được nhiều dạng toán khác như: tính thể tích một khối tứ diện, tìm mối liên hệ giữa các yếu tố trong một hình chóp,... Trong bài báo dưới đây xin giới thiệu với các bạn cách xác định góc phẳng nhị diện đối với một hình chóp và một số bài toán khác có liên quan đến chúng thường gặp trong khi thi tốt nghiệp THPT hoặc thi vào Đại học, Cao đẳng. Ta lần lượt xét góc phẳng nhị diện của một hình chóp trong các trường hợp sau.

## Trường hợp 1. Cạnh nhị diện là một cạnh đáy của hình chóp

Cho hình chóp $SABC$, muốn xác định góc phẳng nhị diện cạnh $AB$ thuộc đáy của hình chóp đó ta dựng một đường cao của hình chóp vuông góc với mặt chứa cạnh $AB$:

- Dựng $SH \perp \text{mp}(ABC)$ (đối với các hình chóp đặc biệt cần chính xác hóa vị trí của $H$ trên mặt phẳng đáy hình chóp).
- Trong $\text{mp}(ABC)$ dựng $HK \perp AB$ ($K \in AB$). Khi đó theo định lí ba đường vuông góc ta có $SK \perp AB$, từ đó $\widehat{SKH}$ là một góc phẳng nhị diện cạnh $AB$ của hình chóp $SABC$ (h. 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/332/figures/nhi-dien-hinh-1.svg' | relative_url }}" alt="Hình 1 — Xác định góc phẳng nhị diện cạnh đáy AB của hình chóp S.ABC">
  <figcaption>Hình 1</figcaption>
</figure>

### Bài tập 1

*a) Cho tứ diện $ABCD$, $AB = a$, số đo nhị diện cạnh $AB$ của tứ diện này là $2\varphi$. Chứng minh công thức tính thể tích $V$ của tứ diện $ABCD$ theo diện tích của các mặt:*

$$V_{ABCD} = \frac{2S_{ABC} \cdot S_{ABD} \cdot \sin 2\varphi}{3a}$$

*b) Giả sử mặt phẳng phân giác của nhị diện cạnh $AB$ của tứ diện $ABCD$ cắt $CD$ tại $E$, chứng minh rằng*

$$S_{ABE} = \frac{2S_{ABC} \cdot S_{ABD} \cos\varphi}{S_{ABC} + S_{ABD}}$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/332/figures/nhi-dien-hinh-2.svg' | relative_url }}" alt="Hình 2 — Tứ diện ABCD và mặt phẳng phân giác nhị diện cạnh AB">
  <figcaption>Hình 2</figcaption>
</figure>

**Lời giải.**

a) Dựng $CH \perp \text{mp}(ABD)$. Trong $\text{mp}(ABD)$ dựng $HK \perp AB$ ($K \in AB$) thì $\widehat{CKH}$ là một góc phẳng nhị diện cạnh $AB$ của tứ diện $ABCD$, do đó $\widehat{CKH} = 2\varphi$ (h. 2). Ta có

$$V_{ABCD} = \frac{1}{3} CH \cdot S_{ABD} = \frac{1}{3} CK\sin 2\varphi \cdot S_{ABD} = \frac{1}{3} \cdot \frac{2S_{ABC}}{a} \cdot \sin 2\varphi \cdot S_{ABD} = \frac{2S_{ABC} \cdot S_{ABD} \cdot \sin 2\varphi}{3a}$$

b) Để ý rằng $V_{ABCD} = V_{ABCE} + V_{ABDE}$. Theo kết quả câu a) và tính chất mặt phẳng phân giác ta có

$$\frac{2S_{ABC} \cdot S_{ABD} \cdot \sin 2\varphi}{3a} = \frac{2S_{ABC} \cdot S_{ABE} \cdot \sin\varphi}{3a} + \frac{2S_{ABD} \cdot S_{ABE} \cdot \sin\varphi}{3a}$$
$$\Rightarrow 2S_{ABC} \cdot S_{ABD} \cdot \cos\varphi = S_{ABE}(S_{ABC} + S_{ABD}) \quad \text{hay} \quad S_{ABE} = \frac{2S_{ABC} \cdot S_{ABD} \cdot \cos\varphi}{S_{ABC} + S_{ABD}} \quad (\text{đpcm})$$

### Bài tập 2

*Cho tứ diện vuông $OABC$ ($OA, OB, OC$ vuông góc với nhau từng đôi một). Gọi $\alpha, \beta, \gamma$ là số đo các góc phẳng nhị diện cạnh $AB, BC, AC$ của tứ diện đó. Chứng minh bất đẳng thức*

$$AB\sin\alpha + BC\sin\beta + CA\sin\gamma \ge 6h$$

*trong đó $h$ là khoảng cách từ $O$ đến $\text{mp}(ABC)$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/332/figures/nhi-dien-hinh-3.svg' | relative_url }}" alt="Hình 3 — Tứ diện vuông OABC và trực tâm H của tam giác ABC">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Vì $CO \perp \text{mp}(AOB)$ nên $CO \perp AB$. Dựng $OC_1 \perp AB$ tại $C_1$ suy ra $AB \perp CC_1$ nên $CC_1$ là đường cao của $\triangle ABC$ và $\widehat{OC_1C} = \alpha$ (h. 3).

Tương tự, kẻ $OA_1 \perp BC$, $OB_1 \perp AC$ và $AA_1, BB_1, CC_1$ cắt nhau tại $H$, ta có $\widehat{OA_1A} = \beta$, $\widehat{OB_1B} = \gamma$.

Gọi $M$ là trung điểm của $AB$, xét $\triangle OHC_1$ có

$$\sin\alpha = \frac{OH}{OC_1} \Rightarrow AB\sin\alpha = \frac{AB \cdot OH}{OC_1} \qquad (1)$$

Nhưng $OC_1 \le OM$, hay $OC_1 \le \dfrac{1}{2}AB$ (2). Từ (1), (2) có $AB\sin\alpha \ge 2OH = 2h$. Chứng minh tương tự: $BC\sin\beta \ge 2h$; $CA\sin\gamma \ge 2h$. Do đó

$$AB\sin\alpha + BC\sin\beta + CA\sin\gamma \ge 6h$$

Đẳng thức xảy ra khi và chỉ khi $OA = OB = OC$, hay tứ diện $OABC$ là tứ diện vuông cân tại $O$.

## Trường hợp 2. Cạnh nhị diện là một cạnh bên của hình chóp

Để xác định góc phẳng nhị diện cạnh $SC$ của hình chóp $SABCD$ (h. 4) ta có thể làm như sau:

- Trong $\text{mp}(SBC)$ dựng $BH \perp SC$ ($H \in SC$).
- Trong $\text{mp}(SDC)$ dựng $HK \perp SC$ ($K \in DC$).

Lúc đó $\widehat{BHK}$ là một góc phẳng nhị diện cạnh $SC$ của hình chóp $SABCD$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/332/figures/nhi-dien-hinh-4.svg' | relative_url }}" alt="Hình 4 — Xác định góc phẳng nhị diện cạnh bên SC của hình chóp S.ABCD">
  <figcaption>Hình 4</figcaption>
</figure>

### Bài tập 3

*Trên $\text{mp}(P)$ cho đường tròn đường kính $AB = 2R$ và $C$ là một điểm trên đường tròn sao cho $\widehat{ABC} = \alpha$. Trên nửa đường thẳng $Ax$ mà $Ax \perp \text{mp}(P)$ lấy điểm $S$ sao cho $SA = h$. Gọi $\beta$ là số đo nhị diện cạnh $SB$ của tứ diện $SABC$. Tính $\sin\beta$ theo $\alpha, h, R$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/332/figures/nhi-dien-hinh-5.svg' | relative_url }}" alt="Hình 5 — Tứ diện SABC với SA vuông góc mặt đáy và góc nhị diện cạnh SB">
  <figcaption>Hình 5</figcaption>
</figure>

**Lời giải.** Trong $\text{mp}(SBC)$ dựng $CH \perp SB$ (1). Trong $\text{mp}(ABC)$ dựng $CK \perp AB$, lúc đó $CK \perp \text{mp}(SAB) \Rightarrow CK \perp SB$ (2).

Từ (1), (2) có $SB \perp \text{mp}(CHK) \Rightarrow \widehat{CHK}$ là một góc phẳng nhị diện cạnh $SB$ của tứ diện $SACB$, tức là $\widehat{CHK} = \beta$ (h. 5).

Cũng vì $CK \perp \text{mp}(SAB)$ nên $CK \perp KH$, hay $\triangle CKH$ vuông tại $K$. Từ đó $\sin\beta = \dfrac{CK}{CH}$ (3). Lại có

$$CK = \frac{CA \cdot CB}{AB} = \frac{4R^2\sin\alpha\cos\alpha}{2R} = 2R\sin\alpha\cos\alpha \qquad (4)$$

Do $SA \perp \text{mp}(ABC)$, $AC \perp CB$ nên $SC \perp BC$ (định lí ba đường vuông góc), suy ra $CH \cdot SB = CS \cdot CB$ hay

$$CH = \frac{CS \cdot CB}{\sqrt{CS^2 + CB^2}} = \frac{2R\cos\alpha\sqrt{h^2 + 4R^2\sin^2\alpha}}{\sqrt{h^2 + 4R^2}} \qquad (5)$$

Thay (4), (5) vào (3) ta được

$$\sin\beta = \frac{\sin\alpha\sqrt{h^2 + 4R^2}}{\sqrt{h^2 + 4R^2\sin^2\alpha}}$$

### Bài tập 4

*Cho hình chóp $S.ABCD$, đáy $ABCD$ là hình vuông cạnh $a$, đường cao hình chóp $SA = h$. Số đo nhị diện cạnh $SC$ là $\varphi$. Tính $\cos\varphi$ theo $a$ và $h$ và chứng tỏ rằng $\varphi > 90^\circ$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/332/figures/nhi-dien-hinh-6.svg' | relative_url }}" alt="Hình 6 — Hình chóp S.ABCD đáy vuông, góc nhị diện cạnh SC">
  <figcaption>Hình 6</figcaption>
</figure>

**Lời giải.** Trong $\text{mp}(SBC)$ dựng $BH \perp SC$ (1). Do $BD \perp AC$, $BD \perp SA$ nên $BD \perp \text{mp}(SAC) \Rightarrow BD \perp SC$ (2).

Từ (1), (2) có $SC \perp \text{mp}(BHD) \Rightarrow DH \perp SC$. Vậy $\widehat{BHD}$ là một góc phẳng nhị diện cạnh $SC$ của hình chóp $SABCD$ hay $\widehat{BHD} = \varphi$ (h. 6). Xét $\triangle BHD$, dễ thấy tam giác này cân tại $H$. Từ đó

$$\cos\varphi = \frac{HB^2 + HD^2 - BD^2}{2HB \cdot HD} = \frac{2HB^2 - BD^2}{2HB^2} = 1 - \frac{BD^2}{2HB^2} \qquad (3)$$

Xét tam giác vuông $SBC$ có:

$$HB \cdot SC = BS \cdot BC \Rightarrow HB^2 = \frac{BS^2 \cdot BC^2}{BS^2 + BC^2} = \frac{a^2(h^2 + a^2)}{h^2 + 2a^2}$$

Thay vào (3) tìm được $\cos\varphi = -\dfrac{a^2}{a^2 + h^2}$. Vì $\cos\varphi < 0$ nên $\varphi > 90^\circ$ (đpcm).

*Nhận xét:* Các bài tập 3, 4 có thể sử dụng kết quả của bài tập 1a để giải.

## Trường hợp 3. Cạnh nhị diện đi qua đỉnh hình chóp và song song với cạnh đáy hình chóp

Giả sử cho hình chóp $SABCD$, đáy $ABCD$ là hình thang $AB \parallel CD$. Để xác định góc phẳng nhị diện tạo bởi hai mặt phẳng $(SAB)$ và $(SCD)$ ta thực hiện các bước dựng sau (h. 7):

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/332/figures/nhi-dien-hinh-7.svg' | relative_url }}" alt="Hình 7 — Góc phẳng nhị diện giữa hai mặt phẳng (SAB) và (SCD) qua giao tuyến Delta">
  <figcaption>Hình 7</figcaption>
</figure>

- Trong $\text{mp}(SAB)$ qua $S$ kẻ đường thẳng $\Delta \parallel AB$ thì $\Delta$ là cạnh của nhị diện $((SAB), \Delta, (SCD))$.
- Dựng $SH \perp AB$, $SK \perp CD$ ta thấy ngay $\widehat{HSK}$ là một góc phẳng nhị diện tạo bởi hai mặt $(SAB), (SCD)$.

### Bài tập 5

*Cho hình chóp tứ giác đều $SABCD$, cạnh đáy bằng $a$, đường cao hình chóp bằng $\dfrac{a}{2}$. Tính số đo góc phẳng nhị diện tạo bởi $\text{mp}(SAB)$ và $\text{mp}(SCD)$.*

**Lời giải.** *(Bạn đọc tự vẽ hình).* Gọi $I, J$ lần lượt là trung điểm của $AB, CD$ còn $O$ là tâm hình vuông $ABCD$, theo trên $\widehat{ISJ}$ là một góc phẳng nhị diện tạo bởi $\text{mp}(SAB)$ và $\text{mp}(SCD)$. Xét $\triangle SIJ$ có $OS = OI = OJ = \dfrac{a}{2}$ nên $\triangle SIJ$ vuông tại $S$ hay $\widehat{ISJ} = 90^\circ$.

## Bài tập đề nghị

- **Bài 1.** Giả sử $\varphi$ là số đo nhị diện cạnh $AD$ của tứ diện $ABCD$. Chứng minh rằng $V_{ABCD} = \dfrac{1}{6} AB \cdot AC \cdot AD \sin\widehat{CAD}\sin\widehat{BAD}\sin\varphi$.
- **Bài 2.** Trong tứ diện $A_1A_2A_3A_4$, gọi $h_i$ ($i = 1, 2, 3, 4$) là các đường cao; $\widehat{(A_iA_j)}$ là các góc nhị diện cạnh $A_iA_j$. Chứng minh rằng các tỉ số $\dfrac{h_i h_j \sin\widehat{(A_iA_j)}}{A_iA_j}$ ($i, j = 1, 2, 3, 4, i \ne j$) đều bằng nhau.
- **Bài 3.** Cho hình chóp $SABC$, $\triangle ABC$ vuông tại $B$, $\widehat{BSC} = 45^\circ$, $\widehat{ASB} = \alpha$. Tính $\alpha$ để số đo góc phẳng nhị diện cạnh $SC$ bằng $60^\circ$.
- **Bài 4.** Cho hình chóp $SABC$, đáy $ABC$ là tam giác đều cạnh $a$, đường cao hình chóp $SA = a$. Trên cạnh $AB$ lấy điểm $M$ sao cho $\widehat{ACM} = \alpha$. Dựng $SN \perp CM$, gọi $H, K$ là chân các đường vuông góc kẻ từ $A$ lên $SN$ và $SC$. Hãy xác định góc phẳng nhị diện tạo bởi các mặt phẳng $(SAH), (SAK)$. Tính $V_{SAHK}$ theo $a, \alpha$.
