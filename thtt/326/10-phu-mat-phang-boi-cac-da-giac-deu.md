---
layout: thtt_article
title: "Phủ mặt phẳng bởi các đa giác đều & Giải đáp: Phân chia tam giác thành các tam giác"
slug: "10-phu-mat-phang-boi-cac-da-giac-deu"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 326
month: "08"
year: 2004
magazine_pages: "22–23"
pages: "22–23"
lang: vi
permalink: /thtt/326/10-phu-mat-phang-boi-cac-da-giac-deu/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/326/photos/banner-muon-mau.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

## Phủ mặt phẳng bởi các đa giác đều

Ta thường gặp bài toán phủ mặt phẳng bởi một số loại hình bằng nhau như khi lát sàn nhà, vẽ hình trên tường, trang trí mảnh vải... mà phần mặt bị phủ có thể mở rộng về mọi phía. Điều kiện để phủ mặt phẳng bởi các hình là giữa các hình không có chỗ hở và các hình không chờm lên nhau.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/326/figures/mm-hinh-1-phu-luc-giac.svg' | relative_url }}" alt="Hình 1 — Phủ mặt phẳng bằng lục giác đều">
  <figcaption>Hình 1</figcaption>
</figure>

Trường hợp đơn giản nhất là chỉ dùng một loại đa giác đều để phủ mặt phẳng. Xét các đa giác đều bằng nhau có $m$ cạnh ($m$ nguyên dương), có góc ở đỉnh là $\alpha$, góc ở tâm đa giác là $\beta$ thì $m\beta = 360^\circ$ và $\alpha + \beta = 180^\circ$ (ở Hình 1 vẽ $m = 6$). Từ đó $\alpha = 180^\circ\left(1 - \dfrac{2}{m}\right)$ suy ra $m \ge 3$ và:
$$60^\circ \le \alpha < 180^\circ. \tag{1}$$

Giả sử quanh đỉnh chung $A$ có $k$ ($k$ nguyên dương) đa giác đều $m$ cạnh kề nhau thì:
$$k\alpha = 360^\circ. \tag{2}$$

Từ $(1)$ và $(2)$ suy ra $3 \le k \le 6$. Xảy ra các trường hợp sau:
- Với $k = 3$ thì $\alpha = 120^\circ, \beta = 60^\circ, m = 6$: hình lục giác đều.
- Với $k = 4$ thì $\alpha = 90^\circ, m = 4$: hình vuông.
- Với $k = 5$ thì $\alpha = 72^\circ, \beta = 108^\circ$, không tồn tại $m$ nguyên.
- Với $k = 6$ thì $\alpha = 60^\circ, \beta = 120^\circ, m = 3$: hình tam giác đều.

Như vậy nếu dùng *một loại đa giác đều* bằng nhau để phủ mặt phẳng thì chỉ dùng được 3 loại hình: *lục giác đều, hình vuông, tam giác đều*.

**Dành cho bạn đọc:** Bạn dùng các loại đa giác đều nào để phủ mặt phẳng sao cho ở mỗi đỉnh chung có 3 đa giác kề nhau, trong đó:
1. Có ba đa giác khác loại?
2. Có hai đa giác cùng loại bằng nhau và một đa giác loại khác?

## Giải đáp: Phân chia tam giác thành các tam giác

*(Đề đăng trong THTT số 322 tháng 4.2004)*

Ta chỉ ra *sự phân chia tam giác có một góc tù thành 7 tam giác nhọn và chứng minh rằng không thể phân chia ít hơn thế.*

**a)** Một trong nhiều cách phân chia $\triangle ABC$ với góc $A$ tù thành $7$ tam giác nhọn: Gọi $M$ là tâm đường tròn nội tiếp $\triangle ABC$ (Hình 2). Từ các giao điểm $H$ và $K$ của đường tròn đó với $MB$ và $MC$ theo thứ tự, kẻ $DE \perp BM$ và $FG \perp MC$ ($D \in AB$; $G \in AC$; $E, F \in BC$).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/326/figures/mm-hinh-2-chia-tam-giac.svg' | relative_url }}" alt="Hình 2 — Phân chia tam giác tù thành 7 tam giác nhọn">
  <figcaption>Hình 2</figcaption>
</figure>

Dễ thấy các góc $\widehat{DAM} = \widehat{GAM}$, $\widehat{BDH} = \widehat{BEH}$, $\widehat{CGK} = \widehat{CFK}$, $\widehat{MDA} = \widehat{MDH}$, $\widehat{MEH} = \widehat{MEF}$, $\widehat{MFE} = \widehat{MFK}$, $\widehat{MGA} = \widehat{MGK}$ đều là góc nhọn. Từ đó các góc $MAD, MAG, MDA, MDH, MEH, MEF, MFE, MFK, MGK, MGA$ đều lớn hơn $45^\circ$. Suy ra các góc $AMD, DME, EMF, FMG, GMA$ đều là góc nhọn.

**b)** Gọi số tam giác được phân chia từ $\triangle ABC$ là $f(ABC)$. Theo câu a thì $\min f(ABC) \le 7$. Ta chứng minh không thể phân chia $\triangle ABC$ thành ít hơn $7$ tam giác nhọn lần lượt dựa vào các nhận xét (NX) sau:
1. Phải dựng tia $AM$ nằm giữa hai tia $AB, AC$ để phân chia góc $A$ tù thành hai góc nhọn.
2. Nếu trong sự phân chia $\triangle ABC$ thành $n + 1$ tam giác ($n > 0$) mà vẫn tồn tại một tam giác không nhọn, chẳng hạn $MNP$, lúc đó $f(ABC) = n + f(MNP) \Rightarrow \min f(ABC) = n + \min f(MNP)$ mà $\min f(ABC) = \min f(MNP) \Rightarrow n = 0$, mâu thuẫn.
3. Từ NX 2 rút ra điểm $M$ của tia $AM$ không thể nằm trên một cạnh $BC$ mà phải nằm trong $\triangle ABC$.
4. Từ điểm $M$ trong $\triangle ABC$ kẻ $n$ tia thì $n \ge 5$ vì nếu $n \le 4$ thì tồn tại $\triangle MNP$ có góc $NMP$ không nhọn. Lúc đó $f(ABC) \ge 3 + f(MNP)$ dẫn đến mâu thuẫn theo NX 2.
5. Nếu từ điểm $M$ nằm trong $\triangle ABC$ kẻ $n \ge 5$ tia mà có tia $MA, MB$ thì $\triangle AMB$ nhọn. Xét các tia còn lại dẫn đến mâu thuẫn theo NX 3. Suy ra không thể kẻ $MB, MC$.
6. Vậy từ điểm $M$ nằm trong $\triangle ABC$ kẻ $n \ge 5$ tia (mà không mâu thuẫn với NX 3) thì phải có ít nhất một tia $MD$ cắt cạnh $AB$, một tia $MG$ cắt cạnh $AC$ và hai tia $ME, MF$ cắt cạnh $BC$ như ở Hình 2; số tam giác được phân chia lúc này ít nhất là $7$.

*Bạn Nguyễn Kim Dũng, 12C, THPT Tam Nông, Phú Thọ có lời giải đúng, được nhận tặng phẩm.* — **PHI PHI**
