---
layout: thtt_article
title: "Dừng lại hay bước tiếp?"
slug: "01-dung-lai-hay-buoc-tiep"
section: "Dành cho Trung học Cơ sở"
author: "Nguyễn Minh Hà (GV Đại học Sư phạm Hà Nội)"
issue: 388
month: "10"
year: 2009
magazine_pages: "1–3"
pages: "1–3"
lang: vi
permalink: /thtt/388/01-dung-lai-hay-buoc-tiep/
---

### 1. Điểm 0 hay điểm 10?

Trong một cuộc thi học sinh giỏi nọ của thành phố kia có một bài toán khá hay.

**Bài toán 1.** *Cho tam giác $ABC$ có $AB < AC$ và $BE, CF$ thứ tự là các đường phân giác kẻ từ $B, C$. Chứng minh rằng $BF < CE$.*

Đáp án của người ra đề rất tự nhiên và đơn giản: Theo tính chất của đường phân giác, chú ý rằng $AB < AC$ (Hình 1), ta có

$$\frac{AF}{BF} = \frac{AC}{BC} > \frac{AB}{CB} = \frac{AE}{CE} \Rightarrow 1 + \frac{AF}{BF} > 1 + \frac{AE}{CE} \Rightarrow \frac{AB}{BF} > \frac{AC}{CE} \Rightarrow \frac{CE}{BF} > \frac{AC}{AB} > 1 \Rightarrow BF < CE. \quad \square$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/388/figures/01-hinh-1.svg' | relative_url }}" alt="Hình 1 — Tam giác ABC với AB < AC và hai đường phân giác BE, CF">
  <figcaption>Hình 1</figcaption>
</figure>

Sẽ chẳng có chuyện gì đáng nói nếu không xuất hiện một thí sinh "Độc đáo" với lời giải rất "độc" như sau (Hình 2):

Đặt $K$ là giao của $BC$ và $EF$. Vì $BE$ là phân giác của góc $\widehat{ABC}$ và vì $\widehat{EBC}$ là góc ngoài của tam giác $EBK$ nên ta có

$$\widehat{EBF} = \widehat{EBC} = \widehat{BEK} + \widehat{BKE} > \widehat{BEK} = \widehat{BEF} \Rightarrow BF < FE. \qquad (1)$$

Vì $CF$ là phân giác của góc $\widehat{ACB}$ và $\widehat{EFC}$ là góc ngoài của tam giác $FCK$ nên ta có

$$\widehat{ECF} = \widehat{FCB} = \widehat{FCK} < \widehat{FCK} + \widehat{FKC} = \widehat{EFC} \Rightarrow FE < CE. \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $BF < CE$. $\square$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/388/figures/01-hinh-2.svg' | relative_url }}" alt="Hình 2 — Giao điểm K của BC và EF thuộc tia đối của tia BC">
  <figcaption>Hình 2</figcaption>
</figure>

Ngay lập tức, hội đồng chấm thi chia thành hai nhóm: nhóm "phủ nhận" và nhóm "thừa nhận". Nhóm "phủ nhận" cho rằng chi tiết quan trọng nhất của lời giải trên là *"$BC, EF$ cắt nhau tại điểm $K$ thuộc tia đối của tia $BC$"*, thí sinh đã không chứng minh chi tiết này nên đề nghị cho 0 điểm. Nhóm "thừa nhận" cho rằng sai sót trên là nhỏ, có thể khắc phục bằng định lí Thalès từ $\dfrac{AF}{BF} = \dfrac{AC}{BC} > \dfrac{AB}{CB} = \dfrac{AE}{CE}$, và lời giải chỉ dùng kiến thức lớp 7 nên đề nghị cho 10 điểm.

*Điểm 0 hay điểm 10?* Sau một hồi tranh luận sôi nổi, cả hai nhóm đi đến thống nhất: quyết định cuối cùng thuộc về Chủ tịch Hội đồng chấm thi (CTHĐCT).

### 2. Lớp 7 hay lớp 8?

Câu chuyện trên đây tôi được nghe từ bạn tôi, một giáo viên toán rất nổi tiếng. CTHĐCT nhận xét rằng lời giải của thí sinh "Độc đáo" chỉ được coi là rất mới, rất sáng tạo nếu có thể hoàn chỉnh nó bằng **kiến thức lớp 7**.

Sau nhiều ngày suy nghĩ, tôi đã tìm được hai cách hoàn chỉnh lời giải của thí sinh "Độc đáo" bằng kiến thức lớp 7.

#### Cách 1. Ta cần có hai bổ đề

**Bổ đề 1.** *Cho tam giác $ABC$ có $AB < AC$ và $BE, CF$ là các đường phân giác. Khi đó $AF < AE$.*

*Chứng minh (Hình 3).* Gọi $I$ là giao của $BE$ và $CF$. Trên tia đối của tia $BA$ lấy điểm $B'$ sao cho $AB' = AC$. Gọi $E'$ là giao của $B'I$ và $AC$ thì $E'$ thuộc đoạn $AE$. Do đó $AE' < AE$. $(1)$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/388/figures/01-hinh-3.svg' | relative_url }}" alt="Hình 3 — Chứng minh Bổ đề 1 bằng cách lấy B' sao cho AB' = AC">
  <figcaption>Hình 3</figcaption>
</figure>

Vì $\triangle AB'C$ cân tại $A$ có $AI$ là phân giác của góc $\widehat{B'AC}$ nên $\triangle IB'C$ cân tại $I$. Suy ra

$$\widehat{E'B'A} = \widehat{IB'A} = \widehat{AB'C} - \widehat{IB'C} = \widehat{ACB'} - \widehat{ICB'} = \widehat{ICA} = \widehat{FCA} \Rightarrow \triangle AB'E' = \triangle ACF \Rightarrow AE' = AF. \qquad (2)$$

Từ $(1)$ và $(2)$ suy ra $AF < AE$.

**Bổ đề 2.** *Cho tam giác $ABC$ có $AB < AC$ và $BP, CQ$ là các đường cao. Khi đó $BP < CQ$.*

*Chứng minh (Hình 4).* Trên đoạn $AC$ lấy điểm $C'$ sao cho $AC' = AB$. Gọi $Q'$ là hình chiếu của $C'$ trên $AB$. Dễ thấy $C'Q' < CQ$. $(1)$ Vì $\triangle ABC'$ cân tại $A$ có $BP, C'Q'$ là các đường cao nên có $BP = C'Q'$. $(2)$ Từ $(1)$ và $(2)$ suy ra $BP < CQ$. *(Lưu ý: có thể chứng minh bổ đề 2 bằng cách nhận xét rằng $BP \cdot AC = CQ \cdot AB = 2S_{ABC}$.)*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/388/figures/01-hinh-4.svg' | relative_url }}" alt="Hình 4 — Chứng minh Bổ đề 2 về hai đường cao BP và CQ">
  <figcaption>Hình 4</figcaption>
</figure>

**Trở lại việc hoàn chỉnh lời giải của thí sinh "Độc đáo" (Hình 5).** Gọi $P, Q$ tương ứng là hình chiếu của $F, E$ trên $AC, AB$; $R, S$ tương ứng là hình chiếu của $F, E$ trên $BC$. Dễ thấy $FP = FR, EQ = ES$. $(1)$ Mặt khác, theo Bổ đề 1, $AF < AE$. Từ đó, áp dụng Bổ đề 2 cho $\triangle AFE$, ta có $FP < EQ$. $(2)$ Từ $(1)$ và $(2)$ suy ra $FR < ES$. Từ đó dễ dàng suy ra $BC, EF$ cắt nhau và giao điểm $K$ của chúng thuộc tia đối của tia $BC$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/388/figures/01-hinh-5.svg' | relative_url }}" alt="Hình 5 — Hình chiếu P, Q, R, S của F và E lên các cạnh tam giác ABC">
  <figcaption>Hình 5</figcaption>
</figure>

#### Cách 2. Có ba trường hợp

- **Trường hợp $\widehat{BAC} < 90^\circ$ (Hình 6).** Trên các tia $BC, CB$ lần lượt lấy các điểm $M, N$ sao cho $BM = BA, CN = CA$. Vì $BA + CA > BC$ nên $M, N$ theo thứ tự thuộc các tia $NC, MB$. $(1)$ Mặt khác, vì $\triangle BME = \triangle BAE$ (c.g.c) và $\triangle CNF = \triangle CAF$ (c.g.c) nên $\widehat{BME} = \widehat{BAE}$ và $\widehat{CNF} = \widehat{CAF}$, do đó $\widehat{NME} = \widehat{BAC}$ và $\widehat{MNF} = \widehat{CAB}$ (theo $(1)$). Suy ra $\widehat{NME} + \widehat{MNF} = 2\widehat{BAC} < 2 \cdot 90^\circ = 180^\circ$. Do đó các tia $ME, NF$ cắt nhau tại $L$. Dễ thấy $L$ thuộc nửa mặt phẳng bờ $BC$ chứa $A$ và tam giác $LMN$ cân tại $L$. $(2)$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/388/figures/01-hinh-6.svg' | relative_url }}" alt="Hình 6 — Cách 2: Lấy M, N trên BC, CB và giao điểm L của ME, NF">
  <figcaption>Hình 6</figcaption>
</figure>

Vì $\triangle BME = \triangle BAE, \triangle CNF = \triangle CAF$ nên $\widehat{IEM} = \widehat{IEA}, \widehat{IFN} = \widehat{IFA}$. Từ đó, chú ý rằng $\widehat{ICM} = \widehat{ICE}, \widehat{IBN} = \widehat{IBF}$, ta có $MI, NI$ là phân giác của các góc $\widehat{LMN}, \widehat{LNM}$. Suy ra $LI$ là phân giác của góc $\widehat{MLN}$. $(3)$ Trên tia $LN$ lấy điểm $F'$ sao cho $LF' = LE$. Theo $(2)$, $EF'$ song song với $BC$. $(4)$ Từ $(2)$ và $(3)$ với chú ý rằng $\widehat{ABC} > \widehat{ACB}$ (vì $AB < AC$), ta có

$$\widehat{F'IN} = \widehat{EIM} = \widehat{EIA} = \frac{1}{2}\widehat{ABC} + \frac{1}{2}\widehat{BAC} > \frac{1}{2}\widehat{ACB} + \frac{1}{2}\widehat{CAB} = \widehat{FIA} = \widehat{FIN}.$$

Suy ra $F$ thuộc đoạn $F'N$. $(5)$ Từ $(4)$ và $(5)$ suy ra $EF, BC$ cắt nhau và giao điểm $K$ của chúng thuộc tia đối của tia $BC$.

- Các trường hợp $\widehat{BAC} > 90^\circ$ và $\widehat{BAC} = 90^\circ$ được giải quyết một cách tương tự (bạn đọc tự kiểm tra). $\square$

### 3. Dừng lại hay bước tiếp?

Tôi đã có thể dừng lại? Vâng! Nhưng tôi không muốn thế, tôi muốn bước tiếp trên con đường tìm kiếm những điều mới lạ. Tất cả những gì mà tôi vừa đề cập đến đều liên quan chặt chẽ tới *bài toán Steiner – Lehmus mở rộng*, bài toán rất quen thuộc và khá nổi tiếng của hình học sơ cấp. Cách chứng minh chỉ sử dụng kiến thức lớp 7 mà tôi trình bày dưới đây có vẻ đẹp riêng của nó.

**Bài toán 2 (Steiner – Lehmus mở rộng).** *Cho tam giác $ABC$ có $AB \le AC$ và $BE, CF$ là các đường phân giác. Chứng minh rằng $BE \le CF$.*

*Chứng minh.* Có hai trường hợp:

- **Trường hợp 1.** $AB < AC$ (Hình 7). Theo Bài toán 1, do $BF < CE$, suy ra tồn tại điểm $G$ thuộc đoạn $CE$ sao cho $GE = BF$. Theo Bổ đề 1, $AF < AE$. Do đó $\widehat{AEF} < \widehat{AFE}$, suy ra $\widehat{BFE} < \widehat{GEF}$. Từ đó, với chú ý rằng $FE = EF; FB = EG$, ta có $BE < GF$ (xét hai tam giác $BEF$ và $GFE$). $(1)$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/388/figures/01-hinh-7.svg' | relative_url }}" alt="Hình 7 — Chứng minh bài toán Steiner-Lehmus mở rộng bằng kiến thức lớp 7">
  <figcaption>Hình 7</figcaption>
</figure>

Mặt khác, vì góc ngoài của tam giác lớn hơn góc trong không kề với nó nên:

$$\widehat{FGC} > \widehat{FEC} > \widehat{AFE} > \widehat{ABE} = \frac{1}{2}\widehat{ABC} > \frac{1}{2}\widehat{ACB} = \widehat{ACF} = \widehat{GCF}.$$

Suy ra $GF < CF$. $(2)$ Từ $(1)$ và $(2)$ suy ra $BE < CF$.

- **Trường hợp 2.** $AB = AC$. Dễ thấy $BE = CF$.

Tóm lại, $BE \le CF$. Đẳng thức xảy ra khi và chỉ khi $AB = AC$.

*Dừng lại hay bước tiếp?* Câu trả lời phụ thuộc vào năng lực và ý chí của mỗi người. Tuy nhiên, có một điều chắc chắn rằng, nếu ai đó cứ luôn dừng lại một cách dễ dãi thì người ấy sẽ không bao giờ có thể trở thành một học sinh giỏi toán.
