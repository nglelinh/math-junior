---
layout: thtt_article
title: "Một cách trình bày sơ cấp về hướng trong mặt phẳng (Không dùng chiều quay kim đồng hồ)"
slug: 04-mot-cach-trinh-bay-so-cap-ve-huong-trong-mat-phang
section: "Tìm hiểu sâu thêm Toán học phổ thông"
author: "Đoàn Quỳnh (Hà Nội)"
issue: 470
month: "08"
year: 2016
magazine_pages: "8–11"
pages: [10, 11, 12, 13]
lang: vi
permalink: /thtt/470/04-mot-cach-trinh-bay-so-cap-ve-huong-trong-mat-phang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/470/photos/header-tim-hieu-sau-them.webp' | relative_url }}" alt="Chuyên mục Tìm hiểu sâu thêm Toán học phổ thông">
</figure>

**Mẹo vặt: Không dùng đồng hồ vẫn biết được hai góc định hướng có cùng hướng.**

Nhắc lại rằng mỗi góc định hướng gốc $O$ trong mặt phẳng là một cặp tia (có thứ tự) gốc $O$. Sau đây chỉ xét góc định hướng gốc $O$ mà hai tia của nó không cùng phương (không cùng nằm trên đường thẳng). Để xem hai góc định hướng gốc $O$ như thế là $(Ox, Oy),\; (Ou, Ov)$ có cùng hướng ta thường dùng đồng hồ, xem khi quay theo con đường ngắn nhất từ $Ox$ đến $Oy$ và từ $Ou$ đến $Ov$ thì các quay đó có cùng chiều hay cùng ngược chiều quay kim đồng hồ (để trên mặt phẳng).

Mất đồng hồ, làm sao biết $(Ox, Oy),\; (Ou, Ov)$ cùng hướng hay khác hướng?

Gọi $s$ là phép đối xứng trục biến $Ox$ thành $Ou$ thì ta có: $(Ox, Oy)$ và $(Ou, Ov)$ cùng hướng khi và chỉ khi $s$ biến nửa mặt phẳng chứa $Oy$ với bờ là đường thẳng chứa $Ox$ thành nửa mặt phẳng không chứa $Ov$ với bờ là đường thẳng chứa $Ou$ (h.1). Nói cách khác để dễ vẽ hình ta làm như sau:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/470/figures/huong-hinh-1.svg' | relative_url }}" alt="Hình 1 — Phép đối xứng trục s biến Ox thành Ou">
  <figcaption>Hình 1</figcaption>
</figure>

Vẽ một đường tròn $(C)$ tâm $O$. Trên $(C)$, mỗi nửa đường tròn có hai mút, bỏ đi một mút, giữ lại mút $A$ thì tập điểm còn lại được gọi là nửa đường tròn gốc $A$. Mỗi điểm $A$ của $(C)$ xác định hai nửa đường tròn gốc $A$, chúng có chung một điểm duy nhất $A$. Giả sử các tia $Ox, Oy, Ou, Ov$ cắt $(C)$ theo thứ tự tại $X, Y, U, V$. Khi đó:

*Cách 1:* Nếu $s$ là phép đối xứng trục với trục là đường thẳng qua $O$, $s$ biến $X$ thành $U$ thì hai góc $(Ox, Oy),\; (Ou, Ov)$ cùng hướng khi và chỉ khi $s$ biến nửa đường tròn gốc $X$ chứa $Y$ thành nửa đường tròn gốc $U$ không chứa $V$ (h.2).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/470/figures/huong-hinh-2.svg' | relative_url }}" alt="Hình 2 — Nửa đường tròn X* và ảnh s(X*)">
  <figcaption>Hình 2</figcaption>
</figure>

*Cách 2:* (phát biểu một cách "hình học" hơn và chi tiết hơn cách 1) Kí hiệu $X^*$ là nửa đường tròn gốc $X$ chứa $Y$, $U^*$ là nửa đường tròn gốc $U$ chứa $V$ thì hai góc $(Ox, Oy),\; (Ou, Ov)$ cùng hướng khi và chỉ khi có 1 trong 4 điều kiện:

1) $X^* = U^*$;
2) $X^* \cap U^* = \varnothing$;
3) $X \in U^*,\; U \notin X^*$;
4) $X \notin U^*,\; U \in X^*$.

(2 điều kiện đầu rất dễ thử! 2 điều kiện sau nên dùng hình vẽ để kiểm tra!) (h.3, 4, 5, 6).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/470/figures/huong-hinh-3.svg' | relative_url }}" alt="Hình 3 — Điều kiện 1">
  <figcaption>Hình 3</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/470/figures/huong-hinh-4.svg' | relative_url }}" alt="Hình 4 — Điều kiện 2">
  <figcaption>Hình 4</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/470/figures/huong-hinh-5.svg' | relative_url }}" alt="Hình 5 — Điều kiện 3">
  <figcaption>Hình 5</figcaption>
</figure>

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/470/figures/huong-hinh-6.svg' | relative_url }}" alt="Hình 6 — Điều kiện 4">
  <figcaption>Hình 6</figcaption>
</figure>

**Chú ý:** Nếu cho phép dùng trực giác (nhưng vẫn không dùng trực giác chiều quay của kim đồng hồ), để xét xem góc định hướng giữa hai tia không cùng phương $(Ox, Oy)$ có hướng dương ("ngược chiều quay kim đồng hồ"), ta hãy:

- Đứng hướng mặt về phía tia $Ox$ (coi mặt phẳng chứa $Ox, Oy$ nằm ngang) thì tia $Oy$ nằm trong nửa mặt phẳng bờ $Ox$ về phía tay trái của ta.
- Hoặc đặt gáy cuốn sách đang mở dọc $Ox$ theo hướng $Ox$ (dòng dưới lên dòng trên theo hướng $Ox$) thì $Oy$ nằm ở trang trái cuốn sách.

Chắc độc giả còn nhiều cách khác?

Bây giờ chúng ta tiếp tục nội dung này với lập luận chặt chẽ hơn (xem thêm [1], [2]).

---

**1.** Với mỗi tia $Ox$, kí hiệu $Ox^*$ là nửa mặt phẳng với bờ là đường thẳng $Ox$, bỏ đi tia đối của tia $Ox$ (tức là hợp của tia mở $Ox \setminus \{O\}$ với một nửa mặt phẳng mở với bờ là đường thẳng $Ox$). $Ox^*$ gọi là **nửa phẳng với tia khởi đầu $Ox$**.

Mỗi tia $Ox$ xác định hai nửa phẳng với tia khởi đầu $Ox$, giao của chúng là tia mở $Ox \setminus \{O\}$.

**2.** $Ox^*$ gọi là **cùng hướng** với $Ox'^*$, viết $Ox^* \sim Ox'^*$, nếu có một trong bốn điều kiện:

1) $Ox^* = Ox'^*$;
2) $Ox^* \cap Ox'^* = \varnothing$;
3) $Ox \setminus \{O\} \subset Ox'^*,\; Ox' \setminus \{O\} \not\subset Ox^*$;
4) $Ox \setminus \{O\} \not\subset Ox'^*,\; Ox' \setminus \{O\} \subset Ox^*$.

Chứng minh rằng đó là một quan hệ tương đương trong tập hợp các nửa phẳng với tia khởi đầu gốc $O$:

*Cách 1:* Tính phản xạ, đối xứng suy ra trực tiếp từ định nghĩa, dễ chứng minh tính truyền ứng nhờ hình vẽ (chủ yếu chỉ cần xét 2 trường hợp).

*Cách 2:* Cắt bởi đường tròn $(C)$ tâm $O$ thì nửa phẳng với tia khởi đầu $Ox$ trở thành hợp một nửa đường tròn mở của $(C)$ với một điểm mút của nó và hình vẽ trở nên đơn giản hơn (và cũng có thể xây dựng hướng của mặt phẳng tại $O$ nhờ các nửa đường tròn này; cách xây dựng này gần với xây dựng nhờ "đồng hồ"! xem lại cách 2 nói trong "Mẹo vặt").

**3.** Quan hệ tương đương nói trên có đúng hai lớp tương đương. Mỗi lớp tương đương đó gọi là một **hướng của mặt phẳng tại $O$** (chọn một hướng tại $O$ có nghĩa là với mỗi tia $Ox$, chọn một nửa phẳng $Ox^*$ sao cho với mọi $Ox, Ox'$, $Ox^*$ cùng hướng với $Ox'^*$).

**Hướng của mặt phẳng** là họ hướng tại mọi điểm $O$ của mặt phẳng bất biến qua phép tịnh tiến tùy ý của mặt phẳng (tức là phép tịnh tiến biến tia $Ox$ thành tia $O'x'$ thì biến nửa phẳng thuộc hướng tại $O$ thành nửa phẳng thuộc hướng tại $O'$). Cho một nửa phẳng với tia khởi đầu $Ox$ thì nó thuộc một và chỉ một hướng của mặt phẳng.

Có thể chứng minh rằng phép đối xứng qua đường thẳng $\Delta$ đi qua điểm $O$ đảo hướng tại $O$ (tức biến lớp tương đương các nửa phẳng xác định hướng tại $O$ thành lớp tương đương kia) bằng cách xét từng trường hợp tia $Op$ ($Op \setminus \{O\}$ là giao của $\Delta$ với $Ox^*$) tạo với $Ox$ góc hình học $\widehat{xOp}$ có số đo $0$, số đo nằm giữa $0$ và $\pi/2$, số đo $\pi/2$, số đo nằm giữa $\pi/2$ và $\pi$; từ đó phép dời hình thuận (hợp thành của một số chẵn đối xứng trục: tịnh tiến, quay) bảo tồn hướng của mặt phẳng còn phép dời hình nghịch (hợp thành của một số lẻ đối xứng trục) thì đảo hướng của mặt phẳng. Cũng từ cách chứng minh trên dễ suy ra sự tương đương của hai cách 1, 2 trong "mẹo vặt".

(Về trực giác, ta thường dùng **hướng xác định bởi nửa phẳng trái** (mà dùng trực giác "đồng hồ" ta thường gọi định hướng ngược chiều quay kim đồng hồ) như trình bày trong phần mở đầu "Mẹo vặt": đặt gáy sách đang mở dọc theo $Ox$, dòng cuối lên dòng trên theo hướng của $Ox$, thì $Ox^*$ là nửa phẳng của trang bên trái; do hướng của mặt phẳng bất biến qua phép dời hình thuận nên định nghĩa đó là thỏa đáng tức chẳng hạn hướng đó không phụ thuộc phép dời hình thuận đưa cuốn sách để định hướng đi đâu tùy ý).

**4.** Nhắc lại góc định hướng gốc $O$ trong mặt phẳng là cặp có thứ tự tia $(Ox, Oy)$.

Khi $Ox, Oy$ không cùng nằm trên đường thẳng (tức là $Ox, Oy$ không cùng phương, nói cách khác là $Oy \ne \pm Ox$, $+Ox$ là $Ox$, $-Ox$ là tia đối của tia $Ox$), có đúng một nửa phẳng với tia khởi đầu $Ox$ mà chứa $Oy \setminus \{O\}$. Hai góc định hướng $(Ox, Oy),\; (Ox', Oy')$ ($Oy \ne \pm Ox,\; Oy' \ne \pm Ox'$) gọi là **cùng hướng** nếu nửa phẳng $Ox^*$ mà chứa $Oy \setminus \{O\}$ cùng hướng với nửa phẳng $Ox'^*$ mà chứa $Oy' \setminus \{O\}$. Hai góc định hướng khác đỉnh $(Ox, Oy),\; (O'x', O'y')$ ($Oy \ne \pm Ox,\; O'y' \ne \pm O'x'$) gọi là **cùng hướng** nếu phép tịnh tiến với vectơ $\overrightarrow{O'O}$ đưa $(O'x', O'y')$ thành góc cùng hướng với $(Ox, Oy)$.

Khi đã có hướng tại $O$ thì góc định hướng $(Ox, Oy)$ ($Oy \ne \pm Ox$) gọi là **có hướng dương** nếu nửa phẳng $Ox^*$ mà chứa $Oy \setminus \{O\}$ thuộc hướng tại $O$ (và gọi là **có hướng âm** nếu nửa phẳng $Ox^*$ mà chứa $Oy \setminus \{O\}$ không thuộc hướng tại $O$).

Phép dời hình thuận biến góc định hướng có hướng dương (âm) thành góc định hướng có hướng dương (âm), phép dời hình nghịch biến góc định hướng có hướng dương (âm) thành góc định hướng có hướng âm (dương).

**5.** Khi đã có hướng tại $O$ thì mỗi góc định hướng $(Ox, Oy)$ có một số đo gọi là **số đo chính** kí hiệu $\operatorname{sđ}_0(Ox, Oy)$ xác định như sau:

$$\operatorname{sđ}_0(Ox, Ox) = 0;\quad \operatorname{sđ}_0(Ox, -Ox) = \pi;$$

khi $Oy \ne \pm Ox$,

$$\operatorname{sđ}_0(Ox, Oy) = \pm \operatorname{sđ}\widehat{xOy},$$

lấy dấu cộng hay trừ tùy $(Ox, Oy)$ có hướng dương hay âm.

(Góc định hướng $(Ox, Ox)$ còn gọi là góc định hướng $0$, $(Ox, -Ox)$ còn gọi là góc định hướng bẹt. Ta không đề cập đến hướng của chúng).

Khi mặt phẳng đã có hướng, hai góc định hướng $(Ox, Oy),\; (O'x', O'y')$ gọi là **bằng nhau** nếu chúng có các số đo chính bằng nhau; khi đó số đo chính cho ta một song ánh từ tập các góc định hướng trong mặt phẳng sai khác bằng nhau đến nửa khoảng $(-\pi, \pi]$.

**6.** Ta đã biết rằng nếu tia $Oy$ nằm trong góc hình học $\widehat{xOz}$ thì $\operatorname{sđ}\widehat{xOy} + \operatorname{sđ}\widehat{yOz} = \operatorname{sđ}\widehat{xOz}$ $(*)$. Để mở rộng phép cộng đó cho các tia tùy ý, khi đã có hướng tại $O$, ta qui ước mỗi góc định hướng $(Ox, Oy)$ có vô số **số đo** là

$$\operatorname{sđ}(Ox, Oy) = \operatorname{sđ}_0(Ox, Oy) + 2k\pi,\; k \in \mathbb{Z} \text{ tùy ý};$$

Hiệu hai số đo tùy ý của một góc định hướng là một bội của $2\pi$: ta nói số đo của góc định hướng xác định sai khác $2k\pi$ ($k \in \mathbb{Z}$) hay modulo $2\pi$. Khi đó với ba tia tùy ý $Ox, Oy, Oz$ ta có hệ thức Chasles về số đo của các góc định hướng gốc $O$ là

$$\operatorname{sđ}(Ox, Oz) + \operatorname{sđ}(Oz, Oy) = \operatorname{sđ}(Ox, Oy) + 2k\pi,\; k \in \mathbb{Z},$$

hoặc viết dạng hoán vị vòng quanh:

$$\operatorname{sđ}(Ox, Oy) + \operatorname{sđ}(Oy, Oz) + \operatorname{sđ}(Oz, Ox) = 0 \pmod{2\pi}.$$

*Chứng minh:* Dễ thử trong trường hợp $Ox = Oy$; Để xét trường hợp $Oy = -Ox$, chú ý rằng với mọi tia $Ou, Ov$, ta có $\operatorname{sđ}(Ou, -Ov) = \pi + \operatorname{sđ}(Ou, Ov) \pmod{2\pi}$.

Còn trường hợp $Ox, Oy$ không cùng nằm trên đường thẳng, nếu $Oz$ nằm trong nửa mặt phẳng bờ $Ox$ chứa $Oy$, chỉ cần xét khi $Oz$ thuộc miền góc hình học $xOy$ và khi $Oz$ thuộc miền góc hình học tạo bởi $Oy$ và $-Ox$, để ý rằng khi hai tia $Ou, Ov$ không cùng nằm trên đường thẳng, nếu tia $Ow$ nằm trong miền góc hình học $uOv$ (kể cả khi $Ow$ trùng với $Ou$ hay $Ov$), ta luôn có

$$\operatorname{sđ}(Ou, Ow) + \operatorname{sđ}(Ow, Ov) = \operatorname{sđ}(Ou, Ov) \pmod{2\pi},$$

suy ra từ $(*)$; còn nếu $Oz$ nằm trong nửa mặt phẳng bờ $Ox$ không chứa $Oy$ thì đổi $Oz$ thành $-Oz$.

Như thế là nếu mặt phẳng đã có hướng thì hai góc định hướng $(Ox, Oy),\; (O'x', O'y')$ bằng nhau khi và chỉ khi chúng có cùng số đo modulo $2\pi$.

**7.** Khi đã có hướng tại $O$ thì **phép quay tâm $O$** với góc quay là góc định hướng cho trước gốc $O$ là biến đổi của mặt phẳng biến $O$ thành $O$, biến $M$ khác $O$ thành $M'$ sao cho $OM' = OM$ và góc định hướng $(OM, OM')$ bằng góc định hướng đã cho. Mỗi lớp góc định hướng gốc $O$ bằng nhau hoàn toàn được xác định bởi số đo modulo $2\pi$ của chúng; tập các số đo đó làm thành một nhóm (cộng) là nhóm $\mathbb{R}/2\pi\mathbb{Z}$. Vậy coi cộng hai lớp góc định hướng bằng nhau là cộng các số đo modulo $2\pi$ của chúng thì các lớp góc định hướng bằng nhau này làm thành một nhóm kí hiệu nhóm $A$ đẳng cấu nhóm $\mathbb{R}/2\pi\mathbb{Z}$. Mặt khác kí hiệu $Q$ là nhóm nhân (phép nhân ở đây là hợp thành) các phép quay tâm $O$. Cho hai tia $Ox, Oy$ thì có một và chỉ một phép quay tâm $O$ biến $Ox$ thành $Oy$ nên hệ thức Chasles chứng tỏ nhóm (cộng) $A$ đẳng cấu nhóm $Q$.

Dễ thấy mỗi phép quay tâm $O$ bảo tồn sự bằng nhau của góc định hướng và từ đó suy ra khi mặt phẳng đã có hướng, hai góc định hướng bằng nhau nếu và chỉ nếu có phép dời hình thuận biến góc này thành góc kia. Khi mặt phẳng đã có hướng, đôi khi hai góc định hướng $(Ox, Oy),\; (O'x', O'y')$ gọi là hai góc **đối** (nhau) nếu một góc có một số đo bằng số đối của một số đo của góc kia. Khi đó phép dời hình nghịch biến mỗi góc định hướng thành một góc đối của nó.

**8.** Khi đã có hướng tại $O$ thì mỗi góc định hướng $(Ox, Oy)$ cùng với một số đo của góc đó gọi là một **góc lượng giác** gốc $O$; số này gọi là **số đo** và góc định hướng $(Ox, Oy)$ gọi là **hình biểu diễn của góc lượng giác đó**.

Mỗi số thực là số đo của một góc lượng giác mà hình biểu diễn xác định sai khác bằng nhau. Vậy có thể xem góc lượng giác là một cặp $(\alpha, p(\alpha))$, $\alpha$ là một số thực, $p: \mathbb{R} \to A$, $p(\alpha)$ bằng lớp tất cả góc định hướng nhận $\alpha$ làm một số đo. Rõ ràng $p$ là một toàn cấu nhóm. Khi đã có hướng tại $O$, vạch đường tròn đơn vị $S^1$ tâm $O$ và lấy một điểm $A$ cố định trên đường tròn đó (còn gọi là đường tròn lượng giác) thì điểm $M$ thuộc $S^1$ cùng với một số đo của góc định hướng $(OA, OM)$ xác định một góc lượng giác gốc $O$; $M$ gọi là **điểm biểu diễn góc lượng giác đó**. Mỗi số thực là số đo của một góc lượng giác mà điểm biểu diễn $M$ hoàn toàn xác định. Cũng có thể xem góc lượng giác là một cặp phần tử $(\alpha, q(\alpha))$, $\alpha$ là một số thực, $q: \mathbb{R} \to S^1$, $q(\alpha) = M$, sao cho một số đo của góc định hướng $(OA, OM)$ bằng $\alpha$.

Cho trước số $\alpha$, đôi khi cũng nói phép quay tâm $O$ góc $\alpha$ là phép quay tâm $O$ với góc quay là góc định hướng $p(\alpha)$; khi đó chẳng hạn phép quay tâm $O$ góc $-\pi$ cũng là phép quay tâm $O$ góc $\pi$, và đó là phép đối xứng qua tâm $O$.

**9.** Về góc định hướng giữa hai đường thẳng:

Cặp có thứ tự hai đường thẳng $d, d'$ đi qua điểm $O$ gọi là một **góc định hướng gốc $O$ giữa hai đường thẳng**, kí hiệu $(d, d')$. Giả sử đã có hướng tại $O$. Khi hai đường thẳng đó phân biệt và không vuông góc với nhau, lấy một tia $Ox \subset d$ thì có duy nhất một tia $Oy \subset d'$ sao cho $\operatorname{sđ}\widehat{xOy} < \dfrac{\pi}{2}$; nếu nửa phẳng $Ox^*$ chứa $Oy \setminus \{O\}$ thuộc hướng tại $O$ thì nói $(d, d')$ có **hướng dương**, có **số đo chính** là $m_0(d, d') = \operatorname{sđ}\widehat{xOy}$; nếu nửa phẳng $Ox^*$ chứa $Oy \setminus \{O\}$ không thuộc hướng tại $O$ thì nói $(d, d')$ có **hướng âm**, có **số đo chính** là $m_0(d, d') = -\operatorname{sđ}\widehat{xOy}$ (không đề cập hướng của góc $(d, d')$ mà $d, d'$ vuông góc (góc vuông) cũng như của góc $(d, d)$ (góc 0)). Số đo chính của $(d, d)$ (góc 0) là $0$, số đo chính của góc vuông là $\dfrac{\pi}{2}$ (các điều trên không phụ thuộc $Ox$ đã chọn). Mỗi góc định hướng $(d, d')$ có vô số **số đo** là $m(d, d') = m_0(d, d') + k\pi,\; k \in \mathbb{Z}$ tùy ý. Khi đó, với hai tia $Ox, Ox'$ tùy ý theo thứ tự nằm trên $d, d'$ thì $m(d, d') = \operatorname{sđ}(Ox, Ox') \pmod{\pi}$.

Cho ba đường thẳng $d_1, d_2, d_3$ qua $O$ ta có hệ thức Chasles: $m(d_1, d_2) + m(d_2, d_3) = m(d_1, d_3) + k\pi,\; k \in \mathbb{Z}$. Giả sử mặt phẳng đã có hướng. Hai góc định hướng giữa các cặp đường thẳng (cắt nhau) $(d_1, d'_1),\; (d_2, d'_2)$ gọi là **bằng nhau** nếu chúng có số đo chính bằng nhau, tức có các số đo bằng nhau modulo $\pi$; khi đó chúng bằng nhau nếu và chỉ nếu có phép dời hình thuận biến $d_1$ thành $d_2$, $d'_1$ thành $d'_2$. Số đo chính xác định một song ánh từ tập các lớp bằng nhau của các góc định hướng giữa các cặp đường thẳng qua $O$ đến nửa khoảng $\left(-\dfrac{\pi}{2}, \dfrac{\pi}{2}\right]$. Phép dời hình thuận bảo tồn hướng của các góc định hướng giữa các cặp đường thẳng (khác 0, không vuông), bảo tồn sự bằng nhau của các góc định hướng giữa các cặp đường thẳng. Phép dời hình nghịch làm đảo hướng của các góc định hướng giữa các cặp đường thẳng (khác 0, không vuông).

Cho tam giác $ABC$ trong mặt phẳng đã có hướng thì các góc định hướng giữa các tia $(AB, AC),\; (CA, CB),\; (BC, BA)$ có cùng hướng nhưng các góc định hướng giữa các cặp đường thẳng đó (nếu không có cặp nào vuông góc) không chắc có cùng hướng.

Cho ba điểm phân biệt $A, B, C$ trên đường tròn tâm $O$ thì $2m(CA, CB) = \operatorname{sđ}(OA, OB) \pmod{2\pi}$, nên: Cho hai điểm phân biệt $A, B$ trong mặt phẳng đã có hướng thì quỹ tích các điểm $M$ (khác $A, B$) sao cho góc định hướng giữa các tia $(MA, MB)$ bằng một góc định hướng (giữa các tia) khác $0$, khác bẹt cho trước là một cung tròn (không kể hai mút $A, B$), còn quỹ tích các điểm $M$ (khác $A, B$) sao cho góc định hướng giữa các đường thẳng $(MA, MB)$ bằng một góc định hướng (giữa các đường thẳng) khác $0$ cho trước là một đường tròn đi qua $A, B$ (nhưng không kể $A, B$)...

---

### Tài liệu tham khảo

- **[1]** Đoàn Quỳnh (CB). *Đại số 10 nâng cao, Tài liệu chuyên Đại số 10*. NXB Giáo dục Việt Nam, 2010.
- **[2]** Đoàn Quỳnh (CB). *Tài liệu chuyên Hình học 11*. NXB Giáo dục Việt Nam, 2010.
