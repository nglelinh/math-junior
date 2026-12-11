---
layout: thtt_article
title: "Hình hoa 8 cánh & Giải đáp bài «Tạo ngũ giác đều từ băng giấy»"
slug: "11-toan-hoc-muon-mau-hinh-hoa-8-canh-va-ngu-giac-deu"
section: "Toán học muôn màu"
author: "Phi Phi"
issue: 368
month: "02"
year: 2008
magazine_pages: "29–30"
pages: "29–30"
lang: vi
permalink: /thtt/368/11-toan-hoc-muon-mau-hinh-hoa-8-canh-va-ngu-giac-deu/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/368/photos/banner-muonmau.webp' | relative_url }}" alt="Chuyên mục Toán học muôn màu">
</figure>

## Hình hoa 8 cánh

Nhân dịp đón xuân mới một nhà hàng dự định trang trí bằng cách cắt những mảnh giấy màu hình vuông kích thước như nhau thành hình hoa tám cánh, trong đó có một hình tròn ở trung tâm (bán kính $R$) và tám hình tròn nhỏ (bán kính $r$) sao cho các hình tròn nhỏ tiếp xúc ngoài với nhau từng đôi một và chúng đều tiếp xúc ngoài với hình tròn trung tâm (xem hình 1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/368/figures/fig-11-01.svg' | relative_url }}" alt="Hình 1: Hình hoa 8 cánh">
  <figcaption>Hình 1</figcaption>
</figure>

**Dành cho bạn đọc**

1) Tính tỉ số $\dfrac{R}{r}$.

2) Hỏi phải sắp xếp chín hình tròn nói trên trong mỗi mảnh giấy hình vuông cạnh dài $290\,\text{mm}$ như thế nào để $R$ và $r$ là lớn nhất? Tính các giá trị lớn nhất đó (làm tròn đến $0{,}1\,\text{mm}$).

---

## Giải đáp bài: Tạo ngũ giác đều từ băng giấy
*(Đề đăng trên THTT số 363 tháng 9.2007)*

1) Từ giả thiết ta có $AB \parallel CE$, $AE \parallel BD$, $AC \parallel DE$ (h. 2) nên các tứ giác $ABGE$, $AFDE$ đều là hình bình hành, suy ra $AB = GE$ và $AF = ED$ (1).

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/368/figures/fig-11-02.svg' | relative_url }}" alt="Hình 2: Tạo ngũ giác đều ABCDE từ băng giấy">
  <figcaption>Hình 2</figcaption>
</figure>

Kẻ $AK \perp CE$ và $EH \perp AC$ thì $AK = EH = h$. Dễ thấy $\triangle AEK = \triangle EAH$ nên

$$\widehat{AEK} = \widehat{EAH} = \alpha \Rightarrow AC = CE \qquad (2)$$

Hơn nữa từ $BD \parallel AE$ có $\widehat{CFG} = \widehat{CAE} = \widehat{CEA} = \widehat{CGF}$ nên $CF = CG$ (3).

Từ (2), (3) có $AF = GE$ (4). Từ (1) và (4) có $AB = DE$. Lập luận tương tự suy ra $AB = DE = BC = AE = CD$. Ta có $\widehat{BAC} = \widehat{ACE} = \widehat{CED}$. Từ đó và (2) có $\widehat{BAE} = \widehat{DEA}$. Tương tự cũng có $\widehat{BAE} = \widehat{DEA} = \widehat{CDE} = \widehat{BCD} = \widehat{CBA}$. Suy ra $ABCDE$ là ngũ giác đều.

2) Để mỗi mặt của ngũ giác có màu thì băng giấy phải chứa mặt phải của ít nhất sáu hình thang đều bằng hình thang $ACDE$, nói cách khác, chiều dài mỗi cạnh của băng giấy ít nhất phải là $s = 3(AC + AE)$.

**Cách 1.** Ta có $AE = \dfrac{EH}{\sin\alpha} = \dfrac{h}{\sin\alpha}$, $AC = \dfrac{AI}{\cos\alpha} = \dfrac{AE}{2\cos\alpha} = \dfrac{h}{2\sin\alpha\cos\alpha}$. Từ đó

$$s = 3(AC + AE) = \frac{3h(1 + 2\cos\alpha)}{2\sin\alpha\cos\alpha} = \frac{3(1 + 2\cos 72^\circ)}{\sin 144^\circ} h \approx 8{,}26h \text{ (cm)}.$$

**Cách 2.** Theo tính chất của ngũ giác đều

$$\frac{AE}{AC} = \frac{AM}{AE} = t = \frac{\sqrt{5} - 1}{2} \Rightarrow \begin{cases} AM = t \cdot AE \\ AE = t \cdot AC. \end{cases}$$

Trong $\triangle AEH$ có $h^2 + \left(\dfrac{AM}{2}\right)^2 = AE^2 \Rightarrow h^2 = AE^2\left(\dfrac{4 - t^2}{4}\right) \Rightarrow AE = \dfrac{2h}{\sqrt{4 - t^2}}$.

Từ đó

$$s = 3(AC + AE) = 3\left(AE + \frac{AE}{t}\right) = \frac{6(1 + t)}{t} \cdot \frac{h}{\sqrt{4 - t^2}} \approx 8{,}26h \text{ (cm)}.$$
