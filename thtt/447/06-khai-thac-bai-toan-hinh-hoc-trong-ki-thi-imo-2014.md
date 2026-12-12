---
layout: thtt_article
title: "Khai thác bài toán hình học trong kì thi IMO 2014"
slug: "06-khai-thac-bai-toan-hinh-hoc-trong-ki-thi-imo-2014"
section: "Bạn đọc tìm tòi"
author: "Trần Quang Hùng (GV THPT chuyên KHTN, ĐHQG Hà Nội)"
issue: 447
month: "09"
year: 2014
magazine_pages: "13–15"
pages: "13–15"
lang: vi
permalink: /thtt/447/06-khai-thac-bai-toan-hinh-hoc-trong-ki-thi-imo-2014/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/447/photos/header-ban-doc-tim-toi.webp' | relative_url }}" alt="Bạn đọc tìm tòi">
</figure>

Kì thi IMO năm 2014, ngày thứ 2 có bài toán hình học như sau:

**Bài toán 1.** *Cho tam giác $ABC$ có $\widehat{BAC}$ là góc lớn nhất. Các điểm $P, Q$ thuộc cạnh $BC$ sao cho $\widehat{QAB} = \widehat{BCA}$ và $\widehat{CAP} = \widehat{ABC}$. Gọi $M, N$ lần lượt là các điểm đối xứng của $A$ qua $P, Q$. Chứng minh rằng $BN$ và $CM$ cắt nhau trên đường tròn ngoại tiếp tam giác $ABC$.*

**Lời giải** *(Hình 1).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/447/figures/imo2014-h1.svg' | relative_url }}" alt="Hình 1 — Bài toán 1 IMO 2014">
  <figcaption>Hình 1</figcaption>
</figure>

Gọi $R$ là giao điểm của $BN$ và $CM$. Ta thấy $\triangle ABC \sim \triangle PAC \sim \triangle QBA$, do đó

$$\frac{BQ}{QA} = \frac{PA}{PC} \Rightarrow \frac{QB}{QN} = \frac{PM}{PC}.$$

Mặt khác $\widehat{MPC} = \widehat{NQB}$ nên $\triangle MPC \sim \triangle BQN \Rightarrow \widehat{BNQ} = \widehat{PCM} \Rightarrow$ tứ giác $QCNR$ nội tiếp $\Rightarrow \widehat{CRN} = \widehat{CQN} = \widehat{BAC}$.

Vậy tứ giác $ABRC$ nội tiếp (đpcm).

*Nhận xét.* Bài toán thứ 4 của ngày thứ 2 này là một bài toán không khó và có nhiều lời giải. Cách giải trên có thể coi là cách giải ngắn gọn nhất tiếp cận bài toán này, không những thế nó còn mở ra nhiều hướng tổng quát khác nhau. Trong bài viết này tôi xin giới thiệu một vài hướng tổng quát khác nhau cho bài toán trên.

Trong bài toán, dễ thấy tam giác $APQ$ cân. Việc lấy đối xứng $A$ qua $P, Q$ được $M, N$ thực chất có thể hiểu là $PM \cdot QN = AP \cdot AQ = AP^2 = AQ^2$. Đây là điểm mấu chốt quan trọng.

Chúng ta cùng tìm hiểu mở rộng đầu tiên.

**Bài toán 2.** *Cho tam giác $ABC$ có $\widehat{BAC}$ là góc lớn nhất. Các điểm $P, Q$ thuộc cạnh $BC$ sao cho $\widehat{QAB} = \widehat{BCA}$ và $\widehat{CAP} = \widehat{ABC}$. Gọi $M, N$ lần lượt là các điểm thuộc tia đối của các tia $PA, QA$ sao cho $PM \cdot QN = AP \cdot AQ$. Chứng minh rằng $BN$ và $CM$ cắt nhau trên đường tròn ngoại tiếp tam giác $ABC$.*

*Nhận xét.* Đây là một mở rộng đơn giản và có lời giải hoàn toàn tương tự như bài toán trên. Để tiếp tục mở rộng, ta để ý đến các giả thiết $\widehat{PAB} = \widehat{BCA}$ và $\widehat{CAQ} = \widehat{ABC}$ *(tức $\widehat{CAP} = \widehat{ABC}$, $\widehat{QAB} = \widehat{BCA}$)*. Thực chất các giả thiết này cho thấy đường tròn $(APB)$ tiếp xúc với $AC$ và đường tròn $(AQC)$ tiếp xúc với $AB$. Tiếp điểm có thể thay thế bằng giao điểm. Sau đây là một hướng khai thác cho ý tưởng này.

**Bài toán 3.** *Cho tam giác $ABC$ có các điểm $P, Q$ thuộc cạnh $BC$ sao cho $AP = AQ$. Đường tròn ngoại tiếp tam giác $APB$ cắt $CA$ tại $E$ khác $A$. Đường tròn ngoại tiếp tam giác $AQC$ cắt $AB$ tại $F$ khác $A$. Lấy các điểm $M, N$ lần lượt thuộc tia đối của các tia $PE, QF$ sao cho $PM \cdot QN = PE \cdot QF$. Chứng minh rằng $BN$ và $CM$ cắt nhau trên đường tròn ngoại tiếp tam giác $ABC$.*

**Lời giải** *(Hình 2).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/447/figures/imo2014-h2.svg' | relative_url }}" alt="Hình 2 — Bài toán 3">
  <figcaption>Hình 2</figcaption>
</figure>

Ta nhận thấy $\triangle ABC \sim \triangle PEC \sim \triangle QBF$, do đó kết hợp với giả thiết $PM \cdot QN = PE \cdot QF = QB \cdot PC$ và $\widehat{MPC} = \widehat{NQB}$ (cùng bù với $\widehat{BAC}$) suy ra

$$\triangle MPC \sim \triangle BQN \Rightarrow \widehat{BNQ} = \widehat{PCM} \Rightarrow \text{tứ giác } QCNR \text{ nội tiếp} \Rightarrow \widehat{CRN} = \widehat{CQN} = \widehat{BAC}.$$

Vậy tứ giác $ABRC$ nội tiếp (đpcm).

*Nhận xét.* Khi góc ở đáy của tam giác cân $APQ$ bằng $\widehat{BAC}$, ta có **Bài toán 2**. Đoạn sau lời giải hoàn toàn tương tự. Ta sẽ có một mở rộng ý nghĩa hơn như sau.

**Bài toán 4.** *Cho tam giác $ABC$ có các điểm $P, Q$ thuộc cạnh $BC$ sao cho $AP = AQ$. Đường tròn ngoại tiếp tam giác $APB$ cắt $CA$ tại $E$ khác $A$. Đường tròn ngoại tiếp tam giác $AQC$ cắt $AB$ tại $F$ khác $A$. Lấy các điểm $M, N$ lần lượt thuộc tia đối của các tia $PA, QA$ sao cho $PM \cdot QN = PE \cdot QF$. Chứng minh rằng giao điểm của $BN$ và $CM$ luôn nằm trên một đường tròn cố định khi $M, N$ di chuyển.*

**Lời giải** *(Hình 3).*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/447/figures/imo2014-h3.svg' | relative_url }}" alt="Hình 3 — Bài toán 4">
  <figcaption>Hình 3</figcaption>
</figure>

Gọi $R$ là giao điểm của $BN$ và $CM$. Ta thấy $\widehat{AEB} = \widehat{APB} = \widehat{AQC} = \widehat{AFC}$ suy ra $\widehat{BEC} = \widehat{BFC}$ nên tứ giác $BCEF$ nội tiếp đường tròn $(K)$ cố định. Ta sẽ chứng minh $BN$ và $CM$ cắt nhau trên $(K)$. Thật vậy, ta thấy $\triangle ABC \sim \triangle PEC \sim \triangle QBF$, do đó kết hợp giả thiết $PM \cdot QN = PE \cdot QF = QB \cdot PC$ (vì $\triangle BQF \sim \triangle EPC$) và $\triangle APQ$ cân suy ra $\widehat{MPC} = \widehat{NQB}$. Từ đó $\triangle MPC \sim \triangle BQN \Rightarrow \widehat{BNQ} = \widehat{PCM} \Rightarrow$ tứ giác $QCNR$ nội tiếp

$$\Rightarrow \widehat{CRN} = \widehat{CQN} = 180^\circ - \widehat{CQA} = 180^\circ - \widehat{CFA} = \widehat{BFC}.$$

Từ đó tứ giác $BFCR$ nội tiếp nên $R$ thuộc đường tròn $(K)$ (đpcm).

*Nhận xét.* Khi góc ở đáy của $\triangle APQ$ bằng $\widehat{BAC}$ ta cũng được **Bài toán 2**. Phần sau của lời giải có khác **Bài toán 3** một chút, tuy nhiên ý nghĩa vẫn không đổi. Trên mô hình của bài toán gốc và các bài toán mở rộng còn có nhiều hướng khai thác đáng chú ý sau đây, coi như **bài tập luyện tập**, các bạn hãy tự giải nhé!

## Bài tập luyện tập

**Bài toán 5.** *Cho tam giác $ABC$ có $\widehat{BAC}$ là góc lớn nhất. Các điểm $P, Q$ thuộc cạnh $BC$ sao cho $\widehat{QAB} = \widehat{BCA}$ và $\widehat{CAP} = \widehat{ABC}$. Gọi $M, N$ lần lượt là các điểm thuộc tia đối của các tia $PA, QA$ sao cho $PM \cdot QN = AP \cdot AQ$.*
a) Chứng minh rằng $BN$ và $CM$ cắt nhau tại điểm $R$ trên đường tròn $(O)$ ngoại tiếp $\triangle ABC$.
b) Đường tròn ngoại tiếp $\triangle RMN$ cắt $(O)$ tại $X$ khác $R$. Chứng minh $RX$ luôn đi qua một điểm cố định khi $M, N$ di chuyển.
c) Đường tròn ngoại tiếp $\triangle RBP$ và $\triangle RCQ$ cắt nhau tại $Y$ khác $R$. Chứng minh rằng $RY$ luôn đi qua một điểm cố định khi $R$ di chuyển.
d) Gọi $Z$ là giao điểm của $BM$ và $CN$. Chứng minh rằng $XZ$ luôn đi qua một điểm cố định khi $M, N$ di chuyển.

**Bài toán 6.** *Cho tam giác $ABC$ có các điểm $P, Q$ thuộc cạnh $BC$ sao cho $AP = AQ$. Đường tròn ngoại tiếp $\triangle APB$ cắt $CA$ tại $E$ khác $A$. Đường tròn ngoại tiếp $\triangle AQC$ cắt $AB$ tại $F$ khác $A$. Lấy các điểm $M, N$ lần lượt thuộc tia đối của các tia $PE, QF$ sao cho $PM \cdot QN = PE \cdot QF$.*
a) Chứng minh rằng $BN$ và $CM$ cắt nhau tại điểm $R$ trên đường tròn $(O)$ ngoại tiếp $\triangle ABC$.
b) Gọi $K$ là tâm đường tròn ngoại tiếp $\triangle RMN$. Chứng minh rằng $AK \perp BC$.

**Bài toán 7.** *Cho tam giác $ABC$ có các điểm $P, Q$ thuộc cạnh $BC$ sao cho $AP = AQ$. Đường tròn ngoại tiếp $\triangle APB$ cắt $CA$ tại $E$ khác $A$. Đường tròn ngoại tiếp $\triangle AQC$ cắt $AB$ tại $F$ khác $A$. Lấy các điểm $M, N$ thuộc tia đối tia $PE, QF$ sao cho $PM \cdot QN = PE \cdot QF$.*
a) Chứng minh rằng $BN$ và $CM$ cắt nhau tại điểm $R$ thuộc đường tròn $(O)$ ngoại tiếp $\triangle ABC$.
b) Đường tròn ngoại tiếp $\triangle RMN$ cắt $(O)$ tại $X$ khác $R$. Chứng minh rằng $RX$ luôn đi qua một điểm cố định khi $M, N$ di chuyển.
c) Đường tròn ngoại tiếp $\triangle RBP$ và $\triangle RCQ$ cắt nhau tại $Y$ khác $R$. Chứng minh rằng $RY$ luôn đi qua một điểm cố định khi $M, N$ di chuyển.

**Bài toán 8.** *Cho tam giác $ABC$ có các điểm $P, Q$ thuộc cạnh $BC$ sao cho $AP = AQ$. Đường tròn ngoại tiếp $\triangle APB$ cắt $CA$ tại $E$ khác $A$. Đường tròn ngoại tiếp $\triangle AQC$ cắt $AB$ tại $F$ khác $A$. Lấy các điểm $M, N$ lần lượt thuộc tia đối của các tia $PA, QA$ sao cho $PM \cdot QN = PE \cdot QF$.*
a) Chứng minh rằng $BN$ và $CM$ luôn cắt nhau tại điểm $R$ thuộc một đường tròn $(K)$ cố định khi $M, N$ di chuyển.
b) Gọi $L$ là tâm đường tròn ngoại tiếp $\triangle RMN$. Chứng minh rằng $AL \perp BC$.

**Bài toán 9.** *Cho tam giác $ABC$ có các điểm $P, Q$ thuộc cạnh $BC$ sao cho $AP = AQ$. Đường tròn ngoại tiếp $\triangle APB$ cắt $CA$ tại $E$ khác $A$. Đường tròn ngoại tiếp $\triangle AQC$ cắt $AB$ tại $F$ khác $A$. Lấy các điểm $M, N$ lần lượt thuộc tia đối của các tia $PA, QA$ sao cho $PM \cdot QN = PE \cdot QF$.*
a) Chứng minh rằng $BN$ và $CM$ luôn cắt nhau tại điểm $R$ thuộc một đường tròn $(K)$ cố định khi $M, N$ di chuyển.
b) Đường tròn ngoại tiếp $\triangle RMN$ cắt $(K)$ tại $X$ khác $R$. Chứng minh $RX$ luôn đi qua một điểm cố định khi $M, N$ di chuyển.
c) Đường tròn ngoại tiếp $\triangle RBP$ và $\triangle RCQ$ cắt nhau tại $Y$ khác $R$. Chứng minh rằng $RY$ luôn đi qua một điểm cố định khi $M, N$ di chuyển.

Bạn nào quen với phép nghịch đảo có thể giải thêm bài toán sau.

**Bài toán 10.** *Cho tam giác $ABC$ nội tiếp đường tròn $(O)$. Các điểm $P, Q$ thuộc cung $\widehat{BC}$ không chứa $A$ sao cho $AP = AQ$; $PB, QC$ lần lượt cắt $CA, AB$ tại $E, F$. Lấy các điểm $M, N$ thuộc tia đối của các tia $PA, QA$ sao cho $\dfrac{PM}{PE} \cdot \dfrac{QN}{QF} = \dfrac{AM}{AE} \cdot \dfrac{AN}{AF}$. Đường tròn ngoại tiếp $\triangle ACM$ và $\triangle ABN$ cắt nhau tại $R$ khác $A$. Chứng minh rằng $R$ luôn thuộc một đường tròn cố định khi $M, N$ di chuyển.*

**Lời kết.** Bài toán IMO này tuy là một bài toán không khó, tuy nhiên vẻ đẹp và tính gợi mở của nó là không thể phủ nhận. Nó hoàn toàn xứng đáng là một bài thi IMO. Bên cạnh bài toán gốc, bài toán mở rộng còn rất nhiều ý để khai thác mô hình và phát triển thêm mà trong một bài viết không thể liệt kê hết. Xin dành cho bạn đọc.
