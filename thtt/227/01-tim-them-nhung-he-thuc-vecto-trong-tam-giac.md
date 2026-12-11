---
layout: thtt_article
title: "Tìm thêm những hệ thức véctơ trong tam giác"
slug: "01-tim-them-nhung-he-thuc-vecto-trong-tam-giac"
section: "Tìm hiểu sâu thêm toán học phổ thông"
author: "Mỵ Duy Thọ (Thanh Hóa)"
issue: 227
month: "05"
year: 1996
magazine_pages: "1, 11"
pages: "1, 11"
lang: vi
permalink: /thtt/227/01-tim-them-nhung-he-thuc-vecto-trong-tam-giac/
---

Trong sách giáo khoa và trong một số đề ra trên báo THTT đã cung cấp cho chúng ta một số hệ thức véctơ trong tam giác sau đây:

Cho $\triangle ABC$ gọi $G, H, O, I$ lần lượt là trọng tâm, trực tâm, tâm vòng tròn ngoại tiếp, nội tiếp của $\triangle ABC$:

1. $\overrightarrow{GA} + \overrightarrow{GB} + \overrightarrow{GC} = \overrightarrow{0}$
2. $\tan A\,\overrightarrow{HA} + \tan B\,\overrightarrow{HB} + \tan C\,\overrightarrow{HC} = \overrightarrow{0}$
3. $\sin A\cdot\overrightarrow{IA} + \sin B\cdot\overrightarrow{IB} + \sin C\cdot\overrightarrow{IC} = \overrightarrow{0}$
4. $\sin 2A\cdot\overrightarrow{OA} + \sin 2B\cdot\overrightarrow{OB} + \sin 2C\cdot\overrightarrow{OC} = \overrightarrow{0}$
5. $\overrightarrow{OH} = \overrightarrow{OA} + \overrightarrow{OB} + \overrightarrow{OC}$

Và các bài toán trên đã được giải mỗi bài 1 kiểu khác nhau.

Trước hết ta đưa ra một cách chứng minh chung cho tất cả các hệ thức (1), (2), (3), (4).

### Bài toán

Cho tam giác $ABC$. Trên các đường thẳng $AB$ và $AC$ lấy 2 điểm $E, F$. Đặt $\dfrac{\overline{AE}}{\overline{EB}} = p$, $\dfrac{\overline{AF}}{\overline{FC}} = q$. Hai đường thẳng $BF$ và $CE$ cắt nhau ở $M$. Chứng minh:
$$\overrightarrow{AM} = p\,\overrightarrow{MB} + q\,\overrightarrow{MC}.$$

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/227/figures/fig-01-vecto-bai-toan.svg' | relative_url }}" alt="Hình vẽ Bài toán chung với AI // BF và AK // CE">
  <figcaption>Hình 1 — Chứng minh hệ thức $\overrightarrow{AM} = p\,\overrightarrow{MB} + q\,\overrightarrow{MC}$</figcaption>
</figure>

**Giải.** Kẻ $AI \parallel BF$ cắt đường thẳng $CE$ ở $I$. Kẻ $AK \parallel CE$ cắt đường thẳng $BF$ ở $K$.

Ta có $\overrightarrow{AM} = \overrightarrow{AI} + \overrightarrow{AK}$.

Theo Talét:
$$\frac{\overline{AI}}{\overline{MB}} = \frac{\overline{AE}}{\overline{EB}} = p \Rightarrow \overrightarrow{AI} = p\,\overrightarrow{MB},$$
$$\frac{\overline{AK}}{\overline{MC}} = \frac{\overline{AF}}{\overline{FC}} = q \Rightarrow \overrightarrow{AK} = q\,\overrightarrow{MC}.$$

Từ đó có điều phải chứng minh.

*Chú ý:* Khi $p + q + 1 = 0$ thì $BF \parallel CE$ ta không có điểm $M$.

---

### Các hệ quả trực tiếp

Các hệ thức véctơ đã biết là hệ quả trực tiếp của bài toán này. Thật vậy!

- **Khi $M \equiv G$ là trọng tâm $\triangle ABC$** thì $E, F$ là 2 trung điểm $\Rightarrow p = q = 1$ nên:
$$\overrightarrow{AM} = \overrightarrow{MB} + \overrightarrow{MC} \Rightarrow \overrightarrow{MA} + \overrightarrow{MB} + \overrightarrow{MC} = \overrightarrow{0}.$$

- **Khi $M \equiv H$ là trực tâm $\triangle ABC$** thì $CE, BF$ là 2 đường cao:

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/227/figures/fig-02-vecto-truc-tam.svg' | relative_url }}" alt="Hình vẽ trường hợp M trùng trực tâm H của tam giác ABC">
  <figcaption>Hình 2 — Trường hợp $M \equiv H$ là trực tâm $\triangle ABC$</figcaption>
</figure>

$$\frac{\overline{AE}}{\overline{EB}} = \frac{\dfrac{\overline{CE}}{\overline{EB}}}{\dfrac{\overline{CE}}{\overline{AE}}} = \frac{\tan B}{\tan A} = p, \qquad \frac{\overline{AF}}{\overline{FC}} = \frac{\tan C}{\tan A} = q.$$

*Chú ý:* đúng cả khi $\triangle ABC$ có góc tù.

Vậy:
$$\overrightarrow{AM} = \frac{\tan B}{\tan A}\overrightarrow{MB} + \frac{\tan C}{\tan A}\overrightarrow{MC} \Rightarrow \tan A\,\overrightarrow{MA} + \tan B\,\overrightarrow{MB} + \tan C\,\overrightarrow{MC} = \overrightarrow{0}.$$

- **Khi $M \equiv I$ là tâm vòng tròn nội tiếp** thì $BF$ và $CE$ là 2 phân giác trong. Do đó:
$$\frac{\overline{AE}}{\overline{EB}} = \frac{AE}{EB} = \frac{CA}{CB} = \frac{b}{a} = \frac{\sin B}{\sin A} = p, \qquad \frac{\overline{AF}}{\overline{FC}} = \frac{\sin C}{\sin A} = q.$$

Vậy:
$$\overrightarrow{AM} = \frac{\sin B}{\sin A}\overrightarrow{MB} + \frac{\sin C}{\sin A}\overrightarrow{MC} \Rightarrow \sin A\,\overrightarrow{MA} + \sin B\,\overrightarrow{MB} + \sin C\,\overrightarrow{MC} = \overrightarrow{0}.$$

- **Khi $M \equiv O$ là tâm vòng tròn ngoại tiếp:**

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/227/figures/fig-03-vecto-ngoai-tiep.svg' | relative_url }}" alt="Hình vẽ trường hợp M trùng tâm đường tròn ngoại tiếp O của tam giác ABC">
  <figcaption>Hình 3 — Trường hợp $M \equiv O$ là tâm vòng tròn ngoại tiếp $\triangle ABC$</figcaption>
</figure>

Nhờ định lí hàm số sin trong các tam giác $AOE, BOE$ ta có:
$$\frac{AE}{\sin O_1} = \frac{R}{\sin E_1}, \qquad \frac{EB}{\sin O_2} = \frac{R}{\sin(\pi - E_1)} \Rightarrow \frac{AE}{EB} = \frac{\sin O_1}{\sin O_2}.$$

Nhưng $\sin O_1 = \sin \widehat{AOC} = \sin 2B$ (góc ở tâm) và $\sin O_2 = \sin \widehat{BOC} = \sin 2A$.

$$\Rightarrow \frac{\overline{AE}}{\overline{EB}} = \frac{\sin 2B}{\sin 2A}, \quad \text{tương tự} \quad \frac{\overline{AF}}{\overline{FC}} = \frac{\sin 2C}{\sin 2A}.$$

*Chú ý:* đúng cả khi $\triangle ABC$ có góc tù tức $O$ nằm ngoài tam giác.

Vậy:
$$\overrightarrow{AO} = \frac{\sin 2B}{\sin 2A}\overrightarrow{OB} + \frac{\sin 2C}{\sin 2A}\overrightarrow{OC} \Rightarrow \sin 2A\cdot\overrightarrow{OA} + \sin 2B\cdot\overrightarrow{OB} + \sin 2C\cdot\overrightarrow{OC} = \overrightarrow{0}.$$

---

### Các hệ thức mở rộng mời bạn đọc chứng minh

Tiếp tục cách làm trên các bạn có thể tự tìm đến các đẳng thức sau:

**(6)** Chứng minh rằng ở $\triangle ABC$ các đường nối mỗi đỉnh với tiếp điểm của vòng tròn nội tiếp trên cạnh đối diện đồng quy tại 1 điểm $K$ và:
$$\tan\frac{A}{2}\overrightarrow{KA} + \tan\frac{B}{2}\overrightarrow{KB} + \tan\frac{C}{2}\overrightarrow{KC} = \overrightarrow{0}.$$

**(7)** Gọi $O_1$ là tâm vòng tròn bàng tiếp góc $A$ của $\triangle ABC$. Chứng minh:
$$\sin B\cdot\overrightarrow{O_1B} + \sin C\cdot\overrightarrow{O_1C} - \sin A\cdot\overrightarrow{O_1A} = \overrightarrow{0}.$$

**(8)** Chứng minh rằng ở $\triangle ABC$ các đường nối mỗi đỉnh với tiếp điểm của vòng tròn bàng tiếp góc $A$ trên cạnh đối diện hoặc phần kéo dài, đồng quy tại 1 điểm $L$ và:
$$\tan\frac{B}{2}\overrightarrow{LB} + \tan\frac{C}{2}\overrightarrow{LC} + \tan\frac{A}{2}\overrightarrow{LA} = \overrightarrow{0}.$$

Thêm nữa xin mời các bạn hãy chứng minh các đẳng thức sau ($O, H, G, I$ kí hiệu như trước):

**(9)**
$$\frac{\cos A}{\sin B\sin C}\cdot\overrightarrow{OA} + \frac{\cos B}{\sin A\sin C}\cdot\overrightarrow{OB} + \frac{\cos C}{\sin A\sin B}\cdot\overrightarrow{OC} = \overrightarrow{0}.$$

**(10)**
$$\overrightarrow{OH} = \cot B\cot C\cdot\overrightarrow{OA} + \cot C\cot A\cdot\overrightarrow{OB} + \cot A\cot B\cdot\overrightarrow{OC}.$$

**(11)**
$$3\overrightarrow{GH} = \frac{\cos(B - C)}{\sin B\sin C}\cdot\overrightarrow{OA} + \frac{\cos(C - A)}{\sin A\sin C}\cdot\overrightarrow{OB} + \frac{\cos(A - B)}{\sin A\sin B}\cdot\overrightarrow{OC}.$$

**(12)**
$$2\overrightarrow{OI} = \frac{\sin\dfrac{A}{2}}{\cos\dfrac{B}{2}\cos\dfrac{C}{2}}\overrightarrow{OA} + \frac{\sin\dfrac{B}{2}}{\cos\dfrac{C}{2}\cos\dfrac{A}{2}}\overrightarrow{OB} + \frac{\sin\dfrac{C}{2}}{\cos\dfrac{A}{2}\cos\dfrac{B}{2}}\overrightarrow{OC}.$$

Ở đây tôi chỉ mới xoay quanh một hướng để tìm đến các hệ thức. Có rất nhiều hướng khác nữa. Mong các bạn tìm thêm nhiều nữa các hệ thức véctơ trong tam giác.
