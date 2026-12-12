---
layout: thtt_article
title: "Về bài toán IMO lần thứ 44"
slug: "01-ve-bai-toan-imo-lan-thu-44"
section: "Dành cho Trung học cơ sở"
author: "Nguyễn Đức Trường (GV THCS Đa Tốn, Gia Lâm, Hà Nội)"
issue: 357
month: "03"
year: 2007
magazine_pages: "1–2"
pages: "1–2"
lang: vi
permalink: /thtt/357/01-ve-bai-toan-imo-lan-thu-44/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/357/photos/banner-thcs.webp' | relative_url }}" alt="Chuyên mục Dành cho Trung học cơ sở">
</figure>

Trong kì thi Toán Quốc tế – IMO lần thứ 44 được tổ chức tại Tokyo Nhật Bản ngày 13–14/7/2003 có một bài toán hình học do Phần Lan đề nghị (Bài 4, thi ngày 14/7/2003) như sau:

**Bài toán (*).** *Cho $ABCD$ là một tứ giác nội tiếp. Gọi $P, Q$ và $R$ tương ứng là chân các đường vuông góc hạ từ $D$ xuống các đường thẳng $BC, CA$ và $AB$. Chứng minh rằng $PQ = QR$ khi và chỉ khi các đường phân giác của các góc $\widehat{ABC}$ và $\widehat{ADC}$ cắt nhau tại một điểm nằm trên đường thẳng $AC$.*

Khi vẽ hình bài toán (*), chúng ta nhận thấy rằng có nét của bài toán đường thẳng Simson. Trước hết chúng ta chứng minh bài toán đó.

### Bài toán 1

*Cho $ABCD$ là một tứ giác nội tiếp. Gọi $P, Q$ và $R$ tương ứng là chân các đường vuông góc hạ từ $D$ xuống các đường thẳng $BC, CA$ và $AB$. Chứng minh rằng $P, Q, R$ thuộc một đường thẳng (gọi là đường thẳng Simson).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/357/figures/thcs-hinh-1.svg' | relative_url }}" alt="Hình 1 — Đường thẳng Simson PQR">
  <figcaption>Hình 1</figcaption>
</figure>

**Lời giải** *(h. 1).* Nối $Q$ với $R$, $Q$ với $P$. Ta phải chứng minh $\widehat{AQR} = \widehat{CQP}$.

Thật vậy, từ đề bài ta có các tứ giác $AQDR, DCPQ, BPDR$ đều là tứ giác nội tiếp.

Do đó $\widehat{AQR} = \widehat{ADR}$ (1); $\widehat{CQP} = \widehat{PDC}$ (2).

Mặt khác $\widehat{RDP} = \widehat{ADC}$ (cùng bù với $\widehat{ABC}$). Nên $\widehat{ADR} = \widehat{PDC}$ (3).

Vậy từ (1), (2), (3) suy ra $\widehat{AQR} = \widehat{CQP}$. $\square$

### Trở lại bài toán (*)

Ta thấy rằng để $PQ = QR$ thì $RQ = \dfrac{1}{2}PR$. Vậy phải chăng các đường phân giác của các góc $\widehat{ABC}$ và $\widehat{ADC}$ cắt nhau tại $E$ trên $AC$ sẽ tạo ra tính chất tỉ lệ đoạn thẳng?

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/357/figures/thcs-hinh-2.svg' | relative_url }}" alt="Hình 2 — Dựng điểm M trên tia đối tia DA sao cho DM = DA">
  <figcaption>Hình 2</figcaption>
</figure>

Thật vậy, chúng ta có một lời giải đẹp sau đây.

Trên tia đối của tia $DA$ lấy điểm $M$ sao cho $DM = DA$ *(h. 2)*.

Theo tính chất phân giác trong của tam giác, ta có $E$ thuộc $AC$ khi và chỉ khi

$$\frac{AB}{BC} = \frac{DA}{DC} \left(= \frac{AE}{EC}\right) \Leftrightarrow \frac{AB}{BC} = \frac{DM}{DC}.$$

Mặt khác $\widehat{ABC} = \widehat{MDC}$ (cùng bù với $\widehat{ADC}$) nên

$$\triangle ABC \sim \triangle MDC \Leftrightarrow \widehat{ACB} = \widehat{MCD}, \quad \widehat{CAB} = \widehat{CMD};$$

mà tứ giác $AQDR$ nội tiếp nên $\widehat{DRQ} = \widehat{DAQ}$ và $\widehat{RDQ} = \widehat{CMD} (= \widehat{CAB})$

$$\Leftrightarrow \triangle DRQ \sim \triangle MAC \text{ (g.g)} \Leftrightarrow \frac{RQ}{AC} = \frac{DR}{MA} = \frac{DR}{2\cdot AD} \qquad (4).$$

Dễ thấy $\triangle ADC \sim \triangle RDP$ (g.g) nên

$$\frac{RP}{AC} = \frac{RD}{AD} \qquad (5).$$

Từ (4) và (5) suy ra $RQ = \dfrac{1}{2}RP \Leftrightarrow RQ = QP$. $\square$

Khi giải xong bài toán (*), chúng ta có thể phát biểu bài toán dựng hình sau đây.

### Bài toán 2

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Hãy dựng điểm $D$ trên cung $\overparen{AC}$ sao cho: Nếu $P, Q, R$ tương ứng là chân các đường vuông góc hạ từ $D$ xuống các đường thẳng $BC, CA, AB$ thì $PQ = QR$.*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/357/figures/thcs-hinh-3.svg' | relative_url }}" alt="Hình 3 — Cách dựng điểm D trên cung AC">
  <figcaption>Hình 3</figcaption>
</figure>

**Lời giải.** Dựa vào bài toán (*) ta có cách dựng như sau *(h. 3)*:

- Dựng đường kính $MN$ vuông góc với $AC$.
- Nối $BN$ cắt $AC$ tại $E$.
- Nối $ME$ cắt đường tròn $(O)$ tại $D$. Điểm $D$ là điểm phải dựng.

Bài toán luôn dựng được và có một nghiệm hình. $\square$

Nếu cho $D$ bất kì trên đường tròn ta có bài toán tổng quát hơn sau đây.

### Bài toán 3

*Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Tìm tất cả các điểm $D$ trên đường tròn sao cho thỏa mãn điều kiện: Nếu $P, Q, R$ tương ứng là chân các đường vuông góc hạ từ $D$ xuống các đường thẳng $BC, CA, AB$ thì tồn tại hai trong ba đoạn $PQ, QR, PR$ là bằng nhau.*

Qua lời giải bài toán 2, ta thấy bài toán 3 sẽ có ba nghiệm hình (xin dành cho bạn đọc).

Khi phát triển từ bài toán (*) đến bài toán 3, bất chợt tôi phát hiện ra rằng $\dfrac{AB}{BC} = \dfrac{DA}{DC}$ nếu viết lại là $\dfrac{AB}{DA} = \dfrac{BC}{DC}$ thì gợi ý cho ta đến đường phân giác của các góc $\widehat{BAD}$ và $\widehat{BCD}$. Lại sử dụng bài toán (*) thì hai đường phân giác của các góc $\widehat{BAD}$ và $\widehat{BCD}$ cắt nhau tại một điểm nằm trên $BD$. Ta có bài toán sau đây.

### Bài toán 4

*Cho $ABCD$ là một tứ giác nội tiếp. Gọi $P, Q, R$ tương ứng là chân các đường vuông góc hạ từ $D$ xuống các đường thẳng $BC, CA, AB$. Gọi $I, K, H$ tương ứng là chân các đường vuông góc hạ từ $C$ xuống các đường thẳng $AB, BD, DA$. Chứng minh rằng $PQ = QR$ khi và chỉ khi $IK = KH$.*

*(Ghi chú biên tập: bản in ghi $IK = OH$, thực chất là $IK = KH$.)*

Tuy nhiên, nếu chưa biết được bài toán (*) thì bài toán 4 còn cách giải nào khác chăng? (Xin dành bạn đọc).

### Bài tập tham khảo

Để kết thúc bài viết này, mời các bạn tham khảo một số bài tập sau đây.

**Bài 1.** Cho tam giác $ABC$ nhọn và nội tiếp đường tròn $(O)$. Điểm $M$ thay đổi trên $(O)$. Gọi $H, I, K$ lần lượt là các điểm đối xứng với $M$ qua $BC, CA, AB$. Chứng minh rằng:
a) $I, H, K$ thẳng hàng.
b) Đường thẳng $IHK$ luôn đi qua một điểm cố định.

**Bài 2.** Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Chứng minh rằng không tồn tại hai điểm $M, N$ trên đường tròn $(O)$ sao cho hai đường thẳng Simson của $M, N$ đối với tam giác $ABC$ song song với nhau.

**Bài 3.** Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$. Gọi $R, P$ tương ứng là chân đường vuông góc của $D$ xuống $AB, BC$. Gọi $I, H$ tương ứng là chân đường vuông góc của $C$ xuống $AB, AD$. Chứng minh rằng $RP = IH$.

**Bài 4.** Cho tứ giác $ABCD$ nội tiếp đường tròn $(O)$. Gọi $R, P$ tương ứng là chân đường vuông góc của $D$ xuống $AB, BC$. Gọi $I, H$ tương ứng là chân đường vuông góc của $C$ xuống $AB, AD$. Gọi $E, F$ tương ứng là chân đường vuông góc của $B$ xuống $AD, DC$. Chứng minh rằng $IH, RP, EF$ cắt nhau tại một điểm.
