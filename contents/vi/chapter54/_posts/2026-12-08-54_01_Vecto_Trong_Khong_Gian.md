---
layout: post
title: "Vector trong không gian"
chapter: '54'
order: 1
lang: vi
categories:
- chapter54
lesson_type: required
excerpt: "Phép cộng, trừ, nhân số với vector trong không gian, quy tắc hình hộp và tích vô hướng của hai vector trong không gian."
---

Mọi quy tắc cộng, trừ, nhân số và tích vô hướng của vector trong mặt phẳng $2$D đều mở rộng nguyên vẹn sang không gian $3$ chiều! Ngoài quy tắc ba điểm và hình bình hành, không gian $3$D có thêm một quy tắc rất hữu ích là **quy tắc hình hộp** để cộng ba vector xuất phát từ cùng một đỉnh.

<div class="textbook-objectives" markdown="1">

**Mục tiêu học tập.** Sau bài học này, học sinh có thể:

- áp dụng **quy tắc hình hộp** ($\overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'} = \overrightarrow{AC'}$) trong không gian;
- sử dụng công thức trung điểm, trọng tâm tam giác và **trọng tâm tứ diện**;
- tính **tích vô hướng** của hai vector trong không gian, tính góc giữa hai vector và chứng minh hai đường thẳng vuông góc.

</div>

## Bài toán mở đầu

Tại một công trường, một kiện hàng nặng được giữ thăng bằng bởi ba dây cáp căng theo ba phương khác nhau tạo thành ba cạnh $\overrightarrow{AB}$, $\overrightarrow{AD}$, $\overrightarrow{AA'}$ xuất phát từ cùng một móc treo $A$. Trong mặt phẳng $2$D, khi có hai lực cùng đặt tại $A$, ta dễ dàng tìm hợp lực bằng quy tắc hình bình hành. Nhưng khi bước sang không gian $3$D với ba lực không cùng nằm trên một mặt phẳng, hợp lực tổng cộng hướng theo đường nào và có độ lớn bằng bao nhiêu?

Tương tự, trên một hình khối không gian như tứ diện đều $ABCD$, hai cạnh đối diện $AB$ và $CD$ không hề cắt nhau (chéo nhau). Làm sao kiểm chứng chúng vuông góc với nhau mà không cần dựng thêm hình chiếu phức tạp?

**Câu hỏi:** Quy tắc cộng ba vector chung gốc trong không gian hoạt động ra sao, và làm thế nào sử dụng tích vô hướng để tính góc hoặc chứng minh vuông góc giữa hai đường thẳng chéo nhau?

## Trực giác và Khám phá

Trước hết, mọi phép toán vector trong mặt phẳng (quy tắc ba điểm $\overrightarrow{AB} + \overrightarrow{BC} = \overrightarrow{AC}$, quy tắc hình bình hành, phép trừ $\overrightarrow{AB} - \overrightarrow{AC} = \overrightarrow{CB}$) đều giữ nguyên hoàn toàn trong không gian, bởi vì bất kì hai vector nào cũng có thể tịnh tiến về cùng nằm trong một mặt phẳng!

Khi cộng **ba vector không đồng phẳng** xuất phát từ cùng một đỉnh $A$ của hình hộp $ABCD.A'B'C'D'$, ta chỉ cần áp dụng quy tắc hình bình hành đúng $2$ lần liên tiếp:
1. Trên mặt đáy $ABCD$: $\overrightarrow{AB} + \overrightarrow{AD} = \overrightarrow{AC}$.
2. Trên mặt chéo $ACC'A'$: $\overrightarrow{AC} + \overrightarrow{AA'} = \overrightarrow{AC'}$.

Kết quả gộp lại chính là **quy tắc hình hộp**: tổng ba vector cạnh chung gốc $A$ bằng đúng vector đường chéo $AC'$ xuất phát từ $A$!

Để tính **tích vô hướng** $\vec{u} \cdot \vec{v}$ trên các hình khối không gian mà chưa có toạ độ, chiến lược hiệu quả nhất là **phân tích $\vec{u}$ và $\vec{v}$ theo bộ ba vector cạnh chung một đỉnh** (ví dụ $\overrightarrow{AB}, \overrightarrow{AD}, \overrightarrow{AA'}$ hoặc $\overrightarrow{AB}, \overrightarrow{AC}, \overrightarrow{AD}$), nơi độ dài từng cạnh và góc giữa các cặp cạnh đã biết sẵn.

<div class="reel-video-card" style="max-width:420px;margin:1.25rem auto;">
  <video controls playsinline preload="metadata" style="width:100%;border-radius:14px;background:#060914;box-shadow:0 10px 30px rgba(0,0,0,0.35);">
    <source src="{{ site.baseurl }}/public/videos/reels/mj-5401-space-vectors.mp4" type="video/mp4">
    <track kind="subtitles" srclang="vi" label="Tiếng Việt" src="{{ site.baseurl }}/public/videos/reels/mj-5401-space-vectors.vtt">
  </video>
</div>

## Định nghĩa và Kết quả chính

<div class="textbook-definition" markdown="1">
**Định nghĩa 1 (Vector và góc giữa hai vector trong không gian).**
- **Vector trong không gian** là một đoạn thẳng có hướng. Khái niệm độ dài, cùng phương, cùng hướng, bằng nhau và phép cộng, trừ, nhân với một số thực được định nghĩa tương tự như trong mặt phẳng.
- **Góc giữa hai vector** $\vec{u}, \vec{v}$ khác $\vec{0}$, kí hiệu $(\vec{u}, \vec{v})$, là góc $\widehat{AOB}$ ($0^\circ \le \widehat{AOB} \le 180^\circ$) với $\overrightarrow{OA} = \vec{u}$ và $\overrightarrow{OB} = \vec{v}$.
</div>

<figure style="text-align:center;margin:1.1rem 0;">
  <img src="{{ '/public/images/chapter54/54_01_quy_tac_hinh_hop.svg' | relative_url }}" alt="Quy tắc hình hộp cộng ba vector không đồng phẳng" style="max-width:410px;width:100%;height:auto;border:1px solid #e2e8f0;border-radius:8px;">
</figure>

<div class="textbook-theorem" markdown="1">
**Quy tắc 1 (Quy tắc hình hộp và hệ thức trọng tâm).**
- **Quy tắc hình hộp:** Cho hình hộp $ABCD.A'B'C'D'$. Ta luôn có:

  $$\overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'} = \overrightarrow{AC'}.$$

- **Hệ thức trung điểm:** $I$ là trung điểm $AB \iff \overrightarrow{IA} + \overrightarrow{IB} = \vec{0} \iff \overrightarrow{MA} + \overrightarrow{MB} = 2\overrightarrow{MI}$ (với mọi điểm $M$).
- **Hệ thức trọng tâm tứ diện:** $G$ là **trọng tâm tứ diện** $ABCD$ (trung điểm đoạn nối trung điểm hai cạnh đối) $\iff \overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD} = \vec{0} \iff \overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} + \overrightarrow{MD} = 4\overrightarrow{MG}$ (với mọi điểm $M$).
</div>

<div class="textbook-theorem" markdown="1">
**Tính chất 1 (Tích vô hướng trong không gian).** Với hai vector $\vec{u}, \vec{v}$ khác $\vec{0}$:

$$\vec{u} \cdot \vec{v} = \lvert \vec{u} \rvert \cdot \lvert \vec{v} \rvert \cdot \cos(\vec{u}, \vec{v}), \qquad \vec{u} \perp \vec{v} \iff \vec{u} \cdot \vec{v} = 0.$$

Phép nhân vô hướng có tính chất giao hoán, phân phối đối với phép cộng và $\vec{u}^2 = \lvert \vec{u} \rvert^2$.
</div>

<div class="content-box warning-box textbook-block" markdown="1">
**Lỗi sai thường gặp cần tránh.**
1. **Xác định sai góc giữa hai vector chưa chung gốc:** Trong tam giác đều $ABC$, góc $(\overrightarrow{AB}, \overrightarrow{BC})$ **không phải** $60^\circ$! Vì điểm cuối của $\overrightarrow{AB}$ nối vào điểm đầu của $\overrightarrow{BC}$, nên khi dời về chung gốc góc giữa chúng là góc bù $180^\circ - 60^\circ = 120^\circ$.
2. **Dùng quy tắc hình hộp sai đỉnh:** Công thức $\overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'} = \overrightarrow{AC'}$ đòi hỏi cả $3$ vector đều phải **cùng xuất phát từ đỉnh $A$**. Nếu gặp $\overrightarrow{BA} + \overrightarrow{AD} + \overrightarrow{AA'}$, đó là quy tắc ba điểm nối tiếp chứ không phải quy tắc hình hộp!
</div>

## Ví dụ minh họa và Tính toán

<div class="textbook-example" markdown="1">
**Ví dụ 1 (Chứng minh vuông góc trong tứ diện đều).** Cho tứ diện đều $ABCD$ cạnh $a$. Chứng minh $AB \perp CD$ bằng tích vô hướng.

*Lời giải.*
Phân tích $\overrightarrow{CD}$ theo hai cạnh chung gốc $A$ là $\overrightarrow{CD} = \overrightarrow{AD} - \overrightarrow{AC}$. Khi đó:

$$\overrightarrow{AB} \cdot \overrightarrow{CD} = \overrightarrow{AB} \cdot (\overrightarrow{AD} - \overrightarrow{AC}) = \overrightarrow{AB}\cdot\overrightarrow{AD} - \overrightarrow{AB}\cdot\overrightarrow{AC} = a^2\cos 60^\circ - a^2\cos 60^\circ = 0.$$

Vì $\overrightarrow{AB} \cdot \overrightarrow{CD} = 0$ nên $\overrightarrow{AB} \perp \overrightarrow{CD}$, tức $AB \perp CD$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 2 (Tính độ dài hợp lực bằng quy tắc hình hộp).** Cho hình hộp chữ nhật $ABCD.A'B'C'D'$ có $AB = 3, AD = 4, AA' = 5$. Tính $\lvert \overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'} \rvert$.

*Lời giải.*
Theo quy tắc hình hộp: $\overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'} = \overrightarrow{AC'}$.
Vì $AB, AD, AA'$ đôi một vuông góc nên $\overrightarrow{AB}\cdot\overrightarrow{AD} = \overrightarrow{AD}\cdot\overrightarrow{AA'} = \overrightarrow{AA'}\cdot\overrightarrow{AB} = 0$. Bình phương độ dài:

$$AC'^2 = \left(\overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'}\right)^2 = AB^2 + AD^2 + AA'^2 = 3^2 + 4^2 + 5^2 = 50.$$

Vậy $\lvert \overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'} \rvert = AC' = \sqrt{50} = 5\sqrt{2}$.
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 3 (Tính góc giữa hai vector trong hình lập phương).** Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Tính góc giữa hai vector $\overrightarrow{AC}$ và $\overrightarrow{DA'}$.

*Lời giải.*
Chọn bộ ba vector cạnh chung gốc $A$ đôi một vuông góc: $\overrightarrow{AB}, \overrightarrow{AD}, \overrightarrow{AA'}$ (mỗi vector có độ dài $a$).
- Biểu diễn: $\overrightarrow{AC} = \overrightarrow{AB} + \overrightarrow{AD}$ và $\overrightarrow{DA'} = \overrightarrow{AA'} - \overrightarrow{AD}$.
- Tích vô hướng:

  $$\overrightarrow{AC} \cdot \overrightarrow{DA'} = (\overrightarrow{AB} + \overrightarrow{AD})(\overrightarrow{AA'} - \overrightarrow{AD}) = -\overrightarrow{AD}^2 = -a^2$$

  (vì các tích khác đều vuông góc nên bằng $0$).
- Độ dài: $\lvert \overrightarrow{AC} \rvert = a\sqrt{2}$ và $\lvert \overrightarrow{DA'} \rvert = a\sqrt{2}$.
- Cosin góc giữa hai vector:

  $$\cos(\overrightarrow{AC}, \overrightarrow{DA'}) = \dfrac{-a^2}{a\sqrt{2} \cdot a\sqrt{2}} = -\dfrac{1}{2} \implies (\overrightarrow{AC}, \overrightarrow{DA'}) = 120^\circ.$$
</div>

<div class="textbook-example" markdown="1">
**Ví dụ 4 (Chứng minh tính chất trọng tâm tứ diện).** Cho tứ diện $ABCD$. Gọi $M, N$ lần lượt là trung điểm của $AB, CD$ và $G$ là trung điểm của $MN$. Chứng minh $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD} = \vec{0}$.

*Lời giải.*
- Vì $M$ là trung điểm $AB$ nên $\overrightarrow{GA} + \overrightarrow{GB} = 2\overrightarrow{GM}$.
- Vì $N$ là trung điểm $CD$ nên $\overrightarrow{GC} + \overrightarrow{GD} = 2\overrightarrow{GN}$.
- Cộng hai đẳng thức trên: $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD} = 2(\overrightarrow{GM} + \overrightarrow{GN}) = 2 \cdot \vec{0} = \vec{0}$ (vì $G$ là trung điểm $MN$).
</div>

## Ứng dụng

1. **Tính hợp lực ba dây cáp căng trong không gian.** Một vật nặng được kéo bởi ba lực $\vec{F}_1, \vec{F}_2, \vec{F}_3$ đôi một vuông góc tại cùng một điểm đặt, với độ lớn lần lượt là $300\text{ N}$, $400\text{ N}$ và $1\,200\text{ N}$. Theo quy tắc hình hộp, độ lớn hợp lực $\vec{F} = \vec{F}_1 + \vec{F}_2 + \vec{F}_3$ là:

   $$\lvert \vec{F} \rvert = \sqrt{300^2 + 400^2 + 1\,200^2} = \sqrt{250\,000 + 1\,440\,000} = \sqrt{1\,690\,000} = 1\,300\text{ N}.$$

2. **Tính công cơ học trong không gian $3$D.** Khi một lực không đổi $\vec{F}$ làm vật dịch chuyển theo vector $\vec{d}$ trong không gian, công thực hiện được tính bằng tích vô hướng $A = \vec{F} \cdot \vec{d} = \lvert \vec{F} \rvert \lvert \vec{d} \rvert \cos(\vec{F}, \vec{d})$. Nếu lực nâng hướng thẳng đứng vuông góc với phương dịch chuyển nằm ngang ($\cos 90^\circ = 0$), thì công của lực nâng bằng $0$.

## Bài tập và mở rộng

### Bậc 1: Tính toán cơ bản

![Minh họa quy tắc hình hộp vectơ trong không gian]({{ site.baseurl }}/public/images/chapter54/ex_54_01_box_rule.svg)

1. Cho hình hộp $ABCD.A'B'C'D'$. Rút gọn biểu thức vector: $\vec{u} = \overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{CC'}$.
2. Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Tính các tích vô hướng sau:
   a) $\overrightarrow{AB} \cdot \overrightarrow{B'C'}$; $\qquad$ b) $\overrightarrow{AC} \cdot \overrightarrow{BD}$.

<details markdown="1">
<summary>Đáp án</summary>

1. Vì $\overrightarrow{CC'} = \overrightarrow{AA'}$, áp dụng quy tắc hình hộp: $\vec{u} = \overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'} = \overrightarrow{AC'}$.
2. a) Vì $\overrightarrow{B'C'} = \overrightarrow{AD}$ và $AB \perp AD$, nên $\overrightarrow{AB} \cdot \overrightarrow{B'C'} = 0$.
   b) Trong hình vuông $ABCD$, hai đường chéo $AC \perp BD$ nên $\overrightarrow{AC} \cdot \overrightarrow{BD} = 0$.

</details>

### Bậc 2: Hiểu khái niệm

![Minh họa vectơ nối hai trung điểm trong tứ diện]({{ site.baseurl }}/public/images/chapter54/ex_54_01_tetra_midvec.svg)

1. Cho hình lập phương $ABCD.A'B'C'D'$. Tìm góc giữa các cặp vector sau:
   a) $(\overrightarrow{AB}, \overrightarrow{A'D'})$; $\qquad$ b) $(\overrightarrow{AB}, \overrightarrow{C'A'})$.
2. Cho tứ diện $ABCD$ có $M, N$ lần lượt là trung điểm của $AD$ và $BC$. Chứng minh $\overrightarrow{MN} = \dfrac{1}{2}(\overrightarrow{AB} + \overrightarrow{DC})$.

<details markdown="1">
<summary>Đáp án</summary>

1. a) $\overrightarrow{A'D'} = \overrightarrow{AD}$, mà $AB \perp AD \implies (\overrightarrow{AB}, \overrightarrow{A'D'}) = 90^\circ$.
   b) $\overrightarrow{C'A'} = \overrightarrow{CA}$. Trong tam giác vuông cân $ABC$, $\widehat{BAC} = 45^\circ$, nhưng $\overrightarrow{AB}$ và $\overrightarrow{CA}$ ngược hướng chiều nối nên góc là $180^\circ - 45^\circ = 135^\circ$.
2. Cộng hai cách phân tích $\overrightarrow{MN}$:
   - $\overrightarrow{MN} = \overrightarrow{MA} + \overrightarrow{AB} + \overrightarrow{BN}$;
   - $\overrightarrow{MN} = \overrightarrow{MD} + \overrightarrow{DC} + \overrightarrow{CN}$.
   Vì $\overrightarrow{MA} + \overrightarrow{MD} = \vec{0}$ và $\overrightarrow{BN} + \overrightarrow{CN} = \vec{0}$, cộng lại được $2\overrightarrow{MN} = \overrightarrow{AB} + \overrightarrow{DC} \implies \overrightarrow{MN} = \dfrac{1}{2}(\overrightarrow{AB} + \overrightarrow{DC})$.

</details>

### Bậc 3: Phân tích và Chứng minh

1. Cho tứ diện $ABCD$ có $AB \perp CD$ và $AC \perp BD$. Chứng minh rằng $AD \perp BC$ (gợi ý: viết $\overrightarrow{AD} \cdot \overrightarrow{BC}$ theo các cạnh xuất phát từ $A$).
2. Cho hình chóp $S.ABCD$ có đáy $ABCD$ là hình bình hành. Chứng minh rằng $\overrightarrow{SA} + \overrightarrow{SC} = \overrightarrow{SB} + \overrightarrow{SD}$.

<details markdown="1">
<summary>Đáp án</summary>

1. Phân tích $\overrightarrow{BC} = \overrightarrow{AC} - \overrightarrow{AB}$ và $\overrightarrow{CD} = \overrightarrow{AD} - \overrightarrow{AC}$:
   - $AB \perp CD \implies \overrightarrow{AB}(\overrightarrow{AD} - \overrightarrow{AC}) = 0 \implies \overrightarrow{AB}\cdot\overrightarrow{AD} = \overrightarrow{AB}\cdot\overrightarrow{AC}$.
   - $AC \perp BD \implies \overrightarrow{AC}(\overrightarrow{AD} - \overrightarrow{AB}) = 0 \implies \overrightarrow{AC}\cdot\overrightarrow{AD} = \overrightarrow{AC}\cdot\overrightarrow{AB}$.
   Suy ra $\overrightarrow{AD} \cdot \overrightarrow{BC} = \overrightarrow{AD}(\overrightarrow{AC} - \overrightarrow{AB}) = \overrightarrow{AD}\cdot\overrightarrow{AC} - \overrightarrow{AD}\cdot\overrightarrow{AB} = 0 \implies AD \perp BC$.
2. Gọi $O$ là tâm hình bình hành $ABCD$ (trung điểm cả $AC$ và $BD$):
   $\overrightarrow{SA} + \overrightarrow{SC} = 2\overrightarrow{SO}$ và $\overrightarrow{SB} + \overrightarrow{SD} = 2\overrightarrow{SO}$, nên $\overrightarrow{SA} + \overrightarrow{SC} = \overrightarrow{SB} + \overrightarrow{SD}$.

</details>

### Bậc 4: So sánh và Tư duy phản biện

1. Một bạn phát biểu: "Trong không gian, nếu $\vec{u} \cdot \vec{v} = \vec{u} \cdot \vec{w}$ với $\vec{u} \neq \vec{0}$, thì chắc chắn $\vec{v} = \vec{w}$". Phát biểu này đúng hay sai? Lấy phản ví dụ trên hình lập phương $ABCD.A'B'C'D'$.
2. So sánh tính chất $AB \perp CD$ trong mặt phẳng $2$D (hai đường thẳng vuông góc luôn cắt nhau) với trong không gian $3$D (hai đường thẳng vuông góc có nhất thiết phải cắt nhau không?).

<details markdown="1">
<summary>Đáp án</summary>

1. **Sai!** Từ $\vec{u} \cdot (\vec{v} - \vec{w}) = 0$ chỉ suy ra $\vec{u} \perp (\vec{v} - \vec{w})$, không thể "rút gọn" $\vec{u}$ như phép nhân số thực. Ví dụ trên hình lập phương: $\overrightarrow{AB} \cdot \overrightarrow{AD} = 0$ và $\overrightarrow{AB} \cdot \overrightarrow{AA'} = 0$, nhưng $\overrightarrow{AD} \neq \overrightarrow{AA'}$.
2. Trong không gian $3$D, hai đường thẳng vuông góc có thể **chéo nhau** (không cắt nhau), ví dụ $AB$ và $CD$ trong tứ diện đều ở Ví dụ 1 hoặc $AB$ và $CC'$ trong hình lập phương!

</details>

### Bậc 5: Khám phá mở rộng

1. Nếu ba vector $\vec{a}, \vec{b}, \vec{c}$ không đồng phẳng, mọi vector $\vec{x}$ bất kì trong không gian đều viết được một cách duy nhất dưới dạng $\vec{x} = m\vec{a} + n\vec{b} + p\vec{c}$. Hãy nghĩ xem điều này liên hệ như thế nào với việc gắn $3$ trục toạ độ $Ox, Oy, Oz$ trong bài học tiếp theo?
2. Trên hình hộp bất kì (các cạnh không vuông góc, độ dài $a, b, c$, các góc tại đỉnh $A$ là $\alpha, \beta, \gamma$), công thức tính bình phương đường chéo $AC'^2$ sẽ mở rộng từ $a^2 + b^2 + c^2$ thành biểu thức gì?

**Luyện tập thêm.**

**Bài tập 1 (Nhận biết).** Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Tính $\lvert \overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'} \rvert$.

<details>
<summary>Đáp án</summary>

Theo quy tắc hình hộp: $\overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'} = \overrightarrow{AC'}$.
Độ dài đường chéo hình lập phương cạnh $a$ là $AC' = a\sqrt{3}$.

</details>

**Bài tập 2 (Thông hiểu).** Cho hình lập phương $ABCD.A'B'C'D'$ cạnh $a$. Tính tích vô hướng $\overrightarrow{AB} \cdot \overrightarrow{AC'}$.

<details>
<summary>Đáp án</summary>

$\overrightarrow{AB} \cdot \overrightarrow{AC'} = \overrightarrow{AB} \cdot (\overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'}) = \overrightarrow{AB}^2 + \overrightarrow{AB}\cdot\overrightarrow{AD} + \overrightarrow{AB}\cdot\overrightarrow{AA'} = a^2 + 0 + 0 = a^2$.

</details>

**Bài tập 3 (Vận dụng).** Cho tứ diện $ABCD$ có $G$ là trọng tâm $\triangle BCD$. Chứng minh $\overrightarrow{AB} + \overrightarrow{AC} + \overrightarrow{AD} = 3\overrightarrow{AG}$.

<details>
<summary>Đáp án</summary>

Vì $G$ là trọng tâm $\triangle BCD$ nên $\overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD} = \vec{0}$.
Chèn điểm $G$: $\overrightarrow{AB} + \overrightarrow{AC} + \overrightarrow{AD} = (\overrightarrow{AG} + \overrightarrow{GB}) + (\overrightarrow{AG} + \overrightarrow{GC}) + (\overrightarrow{AG} + \overrightarrow{GD}) = 3\overrightarrow{AG}$.

</details>

## Tóm tắt

<div class="content-box summary-box textbook-block" markdown="1">
- **Quy tắc hình hộp:** $\overrightarrow{AB} + \overrightarrow{AD} + \overrightarrow{AA'} = \overrightarrow{AC'}$ (ba vector cạnh chung gốc $A$).
- **Trọng tâm tứ diện $ABCD$:** $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} + \overrightarrow{GD} = \vec{0}$.
- **Tích vô hướng:** $\vec{u} \cdot \vec{v} = \lvert \vec{u} \rvert \lvert \vec{v} \rvert \cos(\vec{u}, \vec{v})$; muốn tính trên hình khối hãy phân tích các vector theo $3$ cạnh chung gốc!
</div>
