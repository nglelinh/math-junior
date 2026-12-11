---
layout: thtt_article
title: "Điểm Toricelli của tứ diện"
slug: "05-diem-toricelli-cua-tu-dien"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Nguyễn Minh Hà (Hải Phòng)"
issue: 234
month: "12"
year: 1996
magazine_pages: "12–13"
pages: "12–13"
lang: vi
permalink: /thtt/234/05-diem-toricelli-cua-tu-dien/
---

Trong hình học phẳng có một bài toán kinh điển.

**Bài toán 1:** *Cho tam giác $ABC$, hãy tìm trên mặt phẳng $(ABC)$ điểm $M$ sao cho tổng $(MA + MB + MC)$ nhỏ nhất.*

Bài toán 1 đã được giải bởi Toricelli, nhà toán học người Ý.

Có lẽ cũng từ thời Toricelli người ta đã quan tâm tới hai bài toán sau.

**Bài toán 2:** *Cho tam giác $ABC$ và ba số dương $x, y, z$, hãy tìm trên mặt phẳng $(ABC)$ điểm $M$ sao cho tổng $(xMA + yMB + zMC)$ nhỏ nhất.*

**Bài toán 3:** *Cho tứ diện $ABCD$, hãy tìm trong không gian điểm $M$ sao cho tổng $(MA + MB + MC + MD)$ nhỏ nhất.*

Trong báo "Toán học và tuổi trẻ" số 9/1994 tôi đã đưa ra lời giải hoàn chỉnh cho bài toán 2.

Kĩ thuật cơ bản trong lời giải này, xét cho cùng chính là sự phát triển trọn vẹn kĩ thuật mà Toricelli đã dùng để giải bài toán 1. Thật đáng tiếc, kĩ thuật này không còn hiệu lực để giải bài toán 3. Vì vậy, muốn giải bài toán 3, trước hết ta cần giải bài toán 1 theo một cách mới với một kĩ thuật hoàn toàn mới.

## A — Lời giải mới của bài toán 1

**1)** Nếu $\triangle ABC$ có một góc không nhỏ hơn $120^\circ$, chẳng hạn $\widehat{A} \ge 120^\circ$ (Hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/234/figures/fig-05-toricelli-1.svg' | relative_url }}" alt="Hình 1 — Tam giác ABC có góc A không nhỏ hơn 120 độ">
  <figcaption>Hình 1</figcaption>
</figure>

Khi đó:
$$\left|\frac{\overrightarrow{AB}}{AB} + \frac{\overrightarrow{AC}}{AC}\right| \le 1$$
$$\Rightarrow \text{với mọi } M \text{ ta có: } MA + \overrightarrow{MA}\left(\frac{\overrightarrow{AB}}{AB} + \frac{\overrightarrow{AC}}{AC}\right) \ge 0.$$

Từ đó, với mọi $M$ ta có đánh giá sau:
$$MA + MB + MC = MA + \frac{MB \cdot AB}{AB} + \frac{MC \cdot AC}{AC} \ge MA + \frac{\overrightarrow{MB} \cdot \overrightarrow{AB}}{AB} + \frac{\overrightarrow{MC} \cdot \overrightarrow{AC}}{AC}$$
$$= MA + \frac{(\overrightarrow{MA} + \overrightarrow{AB})\overrightarrow{AB}}{AB} + \frac{(\overrightarrow{MA} + \overrightarrow{AC})\overrightarrow{AC}}{AC}$$
$$= MA + \overrightarrow{MA}\left(\frac{\overrightarrow{AB}}{AB} + \frac{\overrightarrow{AC}}{AC}\right) + AB + AC \ge AB + AC.$$

Đẳng thức xảy ra $\Leftrightarrow M$ trùng $A$.

Vậy tổng $(MA + MB + MC)$ nhỏ nhất khi $M$ trùng $A$.

**2)** Nếu $\triangle ABC$ không có góc nào lớn hơn hoặc bằng $120^\circ$ (Hình 2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/234/figures/fig-05-toricelli-2.svg' | relative_url }}" alt="Hình 2 — Điểm Toricelli T bên trong tam giác ABC">
  <figcaption>Hình 2</figcaption>
</figure>

Khi đó, trong tam giác $ABC$ tồn tại (duy nhất) điểm $T$ sao cho:
$$\widehat{BTC} = \widehat{CTA} = \widehat{ATB} = 120^\circ.$$

Dễ thấy:
$$\frac{\overrightarrow{TA}}{TA} + \frac{\overrightarrow{TB}}{TB} + \frac{\overrightarrow{TC}}{TC} = \vec{0}.$$

Từ đó, với mọi $M$ ta có đánh giá sau:
$$MA + MB + MC = \frac{MA \cdot TA}{TA} + \frac{MB \cdot TB}{TB} + \frac{MC \cdot TC}{TC}$$
$$\ge \frac{\overrightarrow{MA} \cdot \overrightarrow{TA}}{TA} + \frac{\overrightarrow{MB} \cdot \overrightarrow{TB}}{TB} + \frac{\overrightarrow{MC} \cdot \overrightarrow{TC}}{TC}$$
$$= \frac{(\overrightarrow{MT} + \overrightarrow{TA})\overrightarrow{TA}}{TA} + \frac{(\overrightarrow{MT} + \overrightarrow{TB})\overrightarrow{TB}}{TB} + \frac{(\overrightarrow{MT} + \overrightarrow{TC})\overrightarrow{TC}}{TC}$$
$$= \overrightarrow{MT}\left(\frac{\overrightarrow{TA}}{TA} + \frac{\overrightarrow{TB}}{TB} + \frac{\overrightarrow{TC}}{TC}\right) + TA + TB + TC = TA + TB + TC.$$

Đẳng thức xảy ra $\Leftrightarrow M$ trùng $T$.

Vậy tổng $(MA + MB + MC)$ nhỏ nhất khi $M$ trùng $T$.

Điểm $T$ được gọi là **điểm Toricelli** của tam giác $ABC$.

Bài toán 1 đã được giải quyết. Kết luận cụ thể xin dành cho bạn đọc.

Lời giải trên khá ngắn gọn. Nhưng điều quan trọng hơn là chất đại số rất cao của nó. Nhờ nó, tôi đã tìm được lời giải của bài toán 3. Do khuôn khổ có hạn của bài viết, tôi chỉ giới thiệu một cách sơ lược lời giải này.

## B — Lời giải sơ lược của bài toán 3

**1)** Nếu xảy ra một trong bốn bất đẳng thức sau:
$$\begin{cases} \left|\dfrac{\overrightarrow{AB}}{AB} + \dfrac{\overrightarrow{AC}}{AC} + \dfrac{\overrightarrow{AD}}{AD}\right| \le 1 \\[8pt] \left|\dfrac{\overrightarrow{BC}}{BC} + \dfrac{\overrightarrow{BD}}{BD} + \dfrac{\overrightarrow{BA}}{BA}\right| \le 1 \\[8pt] \left|\dfrac{\overrightarrow{CD}}{CD} + \dfrac{\overrightarrow{CA}}{CA} + \dfrac{\overrightarrow{CB}}{CB}\right| \le 1 \\[8pt] \left|\dfrac{\overrightarrow{DA}}{DA} + \dfrac{\overrightarrow{DB}}{DB} + \dfrac{\overrightarrow{DC}}{DC}\right| \le 1 \end{cases}$$

Chẳng hạn $\left|\dfrac{\overrightarrow{AB}}{AB} + \dfrac{\overrightarrow{AC}}{AC} + \dfrac{\overrightarrow{AD}}{AD}\right| \le 1$.

Khi đó với mọi $M$ ta có:
$$MA + \overrightarrow{MA}\left(\frac{\overrightarrow{AB}}{AB} + \frac{\overrightarrow{AC}}{AC} + \frac{\overrightarrow{AD}}{AD}\right) \ge 0.$$

Từ đó, với mọi $M$ ta có đánh giá sau:
$$MA + MB + MC + MD = MA + \frac{MB \cdot AB}{AB} + \frac{MC \cdot AC}{AC} + \frac{MD \cdot AD}{AD}$$
$$\ge MA + \frac{\overrightarrow{MB} \cdot \overrightarrow{AB}}{AB} + \frac{\overrightarrow{MC} \cdot \overrightarrow{AC}}{AC} + \frac{\overrightarrow{MD} \cdot \overrightarrow{AD}}{AD}$$
$$= MA + \frac{(\overrightarrow{MA} + \overrightarrow{AB})\overrightarrow{AB}}{AB} + \frac{(\overrightarrow{MA} + \overrightarrow{AC})\overrightarrow{AC}}{AC} + \frac{(\overrightarrow{MA} + \overrightarrow{AD})\overrightarrow{AD}}{AD}$$
$$= MA + \overrightarrow{MA}\left(\frac{\overrightarrow{AB}}{AB} + \frac{\overrightarrow{AC}}{AC} + \frac{\overrightarrow{AD}}{AD}\right) + AB + AC + AD \ge AB + AC + AD.$$

Đẳng thức xảy ra $\Leftrightarrow M$ trùng $A$.

Vậy tổng $(MA + MB + MC + MD)$ nhỏ nhất khi $M$ trùng $A$.

**2)** Nếu đồng thời:
$$\begin{cases} \left|\dfrac{\overrightarrow{AB}}{AB} + \dfrac{\overrightarrow{AC}}{AC} + \dfrac{\overrightarrow{AD}}{AD}\right| > 1 \\[8pt] \left|\dfrac{\overrightarrow{BC}}{BC} + \dfrac{\overrightarrow{BD}}{BD} + \dfrac{\overrightarrow{BA}}{BA}\right| > 1 \\[8pt] \left|\dfrac{\overrightarrow{CD}}{CD} + \dfrac{\overrightarrow{CA}}{CA} + \dfrac{\overrightarrow{CB}}{CB}\right| > 1 \\[8pt] \left|\dfrac{\overrightarrow{DA}}{DA} + \dfrac{\overrightarrow{DB}}{DB} + \dfrac{\overrightarrow{DC}}{DC}\right| > 1. \end{cases}$$

Để giải bài toán trong trường hợp này, ta cần có ba bổ đề. Tôi chỉ phát biểu mà không chứng minh chúng.

- **Bổ đề 1:** Cho tứ diện $ABCD$ nội tiếp mặt cầu $(O)$ bán kính bằng $1$ và $O$ nằm trong (có thể nằm trên mặt, nhưng không nằm trên cạnh) của tứ diện. Đặt:
  $$\begin{cases} \vec{\alpha}_1 = \overrightarrow{OB} + \overrightarrow{OC} + \overrightarrow{OD} \\ \vec{\alpha}_2 = \overrightarrow{OC} + \overrightarrow{OD} + \overrightarrow{OA} \\ \vec{\alpha}_3 = \overrightarrow{OD} + \overrightarrow{OA} + \overrightarrow{OB} \\ \vec{\alpha}_4 = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}. \end{cases}$$
  Khi đó trong bốn số $|\vec{\alpha}_1|, |\vec{\alpha}_2|, |\vec{\alpha}_3|, |\vec{\alpha}_4|$ nếu có một số lớn hơn $1$ thì cũng phải có một số nhỏ hơn $1$.

- **Bổ đề 2:** Cho tứ diện $ABCD$, $M$ là một điểm thay đổi trong tứ diện ($M$ khác $A, B, C, D$). Thế thì tổng $(MA + MB + MC + MD)$ không thể nhận giá trị nhỏ nhất khi $M$ thuộc cạnh tứ diện.

- **Bổ đề 3:** Cho tứ diện $ABCD$ và điểm $O$ nằm trong tứ diện. Khi đó, hai điều kiện sau là tương đương:
  a) $\dfrac{\overrightarrow{OA}}{OA} + \dfrac{\overrightarrow{OB}}{OB} + \dfrac{\overrightarrow{OC}}{OC} + \dfrac{\overrightarrow{OD}}{OD} = \vec{0}$.
  b) $\widehat{AOB} = \widehat{COD};\quad \widehat{AOC} = \widehat{DOB};\quad \widehat{AOD} = \widehat{BOC}$.

Nhờ các bổ đề 1 và 2 ta chứng minh được rằng: trong tứ diện $ABCD$ tồn tại (duy nhất) điểm $T$ có tính chất:
$$\frac{\overrightarrow{TA}}{TA} + \frac{\overrightarrow{TB}}{TB} + \frac{\overrightarrow{TC}}{TC} + \frac{\overrightarrow{TD}}{TD} = \vec{0}.$$

Từ đó, với mọi $M$ ta có đánh giá sau:
$$MA + MB + MC + MD = \frac{MA \cdot TA}{TA} + \frac{MB \cdot TB}{TB} + \frac{MC \cdot TC}{TC} + \frac{MD \cdot TD}{TD}$$
$$\ge \frac{\overrightarrow{MA} \cdot \overrightarrow{TA}}{TA} + \frac{\overrightarrow{MB} \cdot \overrightarrow{TB}}{TB} + \frac{\overrightarrow{MC} \cdot \overrightarrow{TC}}{TC} + \frac{\overrightarrow{MD} \cdot \overrightarrow{TD}}{TD}$$
$$= \frac{(\overrightarrow{MT} + \overrightarrow{TA})\overrightarrow{TA}}{TA} + \frac{(\overrightarrow{MT} + \overrightarrow{TB})\overrightarrow{TB}}{TB} + \frac{(\overrightarrow{MT} + \overrightarrow{TC})\overrightarrow{TC}}{TC} + \frac{(\overrightarrow{MT} + \overrightarrow{TD})\overrightarrow{TD}}{TD}$$
$$= \overrightarrow{MT}\left(\frac{\overrightarrow{TA}}{TA} + \frac{\overrightarrow{TB}}{TB} + \frac{\overrightarrow{TC}}{TC} + \frac{\overrightarrow{TD}}{TD}\right) + TA + TB + TC + TD$$
$$= TA + TB + TC + TD.$$

Đẳng thức xảy ra $\Leftrightarrow M$ trùng $T$.

Vậy tổng $(MA + MB + MC + MD)$ nhỏ nhất khi $M$ trùng $T$.

Nhờ bổ đề 3, điểm $T$ được đặc trưng bởi đặc điểm hình học:
$$\widehat{ATB} = \widehat{CTD};\qquad \widehat{ATC} = \widehat{DTB};\qquad \widehat{ATD} = \widehat{BTC}.$$

Giống như trong trường hợp tam giác, ta gọi $T$ là **điểm Toricelli** của tứ diện $ABCD$.

Bài toán 3 đã được giải quyết. Kết luận cụ thể xin dành cho bạn đọc. Nếu để ý, bạn sẽ thấy một điều rất thú vị: Kết quả nhận được trong trường hợp tứ diện hoàn toàn tương tự kết quả nhận được trong trường hợp tam giác.
