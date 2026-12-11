---
layout: thtt_article
title: "Com pa vui tính: Có hay không? & Kết quả Có chắc chắn không? (TTT2 số 152)"
slug: "09-compa-vui-tinh-co-hay-khong"
section: "Com pa vui tính"
author: "Phạm Tuấn Khải (Hà Nội) & Anh Compa"
issue: 154
month: "12"
year: 2015
magazine_pages: "15"
pages: "15"
lang: vi
permalink: /thtt/154/09-compa-vui-tinh-co-hay-khong/
---

## Kì này: Có hay không?

*Phạm Tuấn Khải (Hà Nội)*

**Bài toán.** Vui vẽ $\triangle ABC$ nội tiếp đường tròn $(O)$, có $\widehat{A} > 90^\circ$ và $AC = 3AB$. Vui bảo Vẻ: «Tồn tại một điểm $D$ trên cung lớn $BC$ sao cho $DC = 3DB$». Vẻ trả lời: «Chỉ có điểm $E$ trên cung lớn $BC$ sao cho $EB = 3EC$». Ý kiến của bạn thế nào?

## Kết quả Com pa vui tính (TTT2 số 152): Có chắc chắn không?

*Anh Compa*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/154/figures/fig-09-compa-152.svg' | relative_url }}" alt="Hình vẽ lời giải Com pa vui tính số 152">
  <figcaption>Tam giác nhọn $ABC$ với đường cao $AH$ và điểm $K$ trên cạnh $BC$.</figcaption>
</figure>

Xét tam giác $ABC$ nhọn với $AB < AC$ (trường hợp $AB > AC$ làm tương tự). Dựng đường cao $AH$ thì điểm $H$ thuộc đoạn $BC$. Kẻ $HE \perp AB$ và $HF \perp AC$, ta có:

$$\widehat{ACH} = 90^\circ - \widehat{CAH} = \widehat{AHF}. \tag{1}$$

Gọi $K$ là điểm nào đó thuộc đoạn thẳng $BC$, kẻ $KM \perp AB$ và $KN \perp AC$. Tứ giác $AMKN$ nội tiếp đường tròn đường kính $AK$ nên:

$$\widehat{AKN} = \widehat{AMN} \quad \text{(hai góc nội tiếp cùng chắn cung } \wideparen{AN}\text{)}. \tag{2}$$

- Giả sử có $\triangle AMN \sim \triangle ACB$ thì $\widehat{AMN} = \widehat{ACB}$. Do đó $\widehat{AKN} = \widehat{ACB}$, suy ra:

$$\widehat{AKC} = \widehat{AKN} + \widehat{NKC} = \widehat{ACB} + \widehat{NKC} = 90^\circ.$$

Vậy điểm $K$ trùng với điểm $H$, điểm $M$ trùng với điểm $E$, điểm $N$ trùng với điểm $F$. Từ $(1)$ và $(2)$ ta có $\widehat{ACB} = \widehat{AHF} = \widehat{AEF}$. Do đó $\triangle AEF \sim \triangle ACB$ (g.g). Suy ra $H$ là một điểm cần tìm.

- Giả sử có $\triangle AMN \sim \triangle ABC$ thì $\widehat{AMN} = \widehat{ABC}$. Do đó $\widehat{AKN} = \widehat{ABC}$, suy ra:

$$\widehat{CAK} = 90^\circ - \widehat{AKN} = 90^\circ - \widehat{ABC} = \widehat{BAH} < \widehat{BAC}.$$

Từ đó nếu dựng tia $AK$ sao cho $\widehat{CAK} = \widehat{BAH}$ thì giao điểm $K$ của tia $AK$ với $BC$ thuộc cạnh $BC$ và $\widehat{AKN} = 90^\circ - \widehat{NAK} = 90^\circ - \widehat{BAH} = \widehat{ABH}$, kết hợp với $(2)$ suy ra $\widehat{AMN} = \widehat{ABC}$. Do đó $\triangle AMN \sim \triangle ABC$ (g.g).

Vì $AB < AC$ nên $\widehat{ACB} < \widehat{ABC}$, suy ra $\widehat{CAK} = \widehat{BAH} < \widehat{CAH}$ và điểm $K$ khác điểm $H$.

- *Ta còn phải xét xem còn điểm $K$ nào để $\triangle AMN \sim \triangle BAC$ hay không?* Giả sử có $\triangle AMN \sim \triangle BAC$ thì $\widehat{MAN} = \widehat{ABC}$, suy ra $\triangle ABC = \triangle BAC$, do đó $\triangle AMN \sim \triangle ABC$, tức là khi $\triangle ABC$ cân với đáy $AB$ thì với điểm $K$ đó vẫn có $\triangle AMN \sim \triangle BAC$ mà không xuất hiện điểm $K$ nào khác.

Lập luận tương tự khi xét $\triangle AMN \sim \triangle BCA$, hoặc $\triangle AMN \sim \triangle CAB$, hoặc $\triangle AMN \sim \triangle CBA$.

Nếu $\triangle ABC$ cân với $AB = AC$ thì điểm $K$ trùng với điểm $H$.

**Kết luận.**
- Nếu $\triangle ABC$ cân với $AB = AC$ thì chỉ có một điểm $K$ cần tìm.
- Nếu $\triangle ABC$ với $AB \ne AC$ thì hai điểm $H$ và $K$ phân biệt nên có hai điểm cần tìm.

Vậy bạn Vui nói đúng chỉ khi $\triangle ABC$ có $AB \ne AC$.

*Kì này chỉ có 1 bạn học sinh (THCS Yên Phong, Bắc Ninh) có bài giải đúng được thưởng.*
