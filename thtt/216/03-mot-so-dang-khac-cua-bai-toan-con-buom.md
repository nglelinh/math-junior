---
layout: thtt_article
title: "Một số dạng khác của bài toán «Con bướm»"
slug: "03-mot-so-dang-khac-cua-bai-toan-con-buom"
section: "Phương pháp giải toán"
author: "Phan Nam Hùng (Quảng Ngãi)"
issue: 216
month: "6"
year: 1995
magazine_pages: "9, 15"
pages: "9, 15"
lang: vi
permalink: /thtt/216/03-mot-so-dang-khac-cua-bai-toan-con-buom/
---

Chắc nhiều bạn trẻ yêu toán đã được làm quen với bài toán «Con bướm». Trong bài viết này tôi muốn được trao đổi bằng những lập luận hợp lí ta có thể đi đến một kết quả mạnh hơn kết quả của bài toán «Con bướm».

Trước hết ta xuất phát từ bài toán «Con bướm».

### Bài toán 1 *(Bài toán con bướm)*

Cho một đường tròn tâm $O$ và dây cung $MN$; gọi $I$ là trung điểm của dây cung đó. Qua $I$ ta kẻ hai dây cung khác là $AB$ và $CD$. Nối $AD$ và $BC$, hai dây cung này lần lượt cắt $MN$ tại $P$ và $Q$. Chứng minh $IP = IQ$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/216/figures/fig-07-con-buom-h1.svg' | relative_url }}" alt="Hình 1 — Bài toán con bướm">
  <figcaption>Hình 1</figcaption>
</figure>

**Giải.** Từ $O$ ta hạ $OK \perp CB$ và $OL \perp AD$. Nối $OP$ và $OQ$.

Dễ thấy tứ giác $OIQK$ nội tiếp được đường tròn, vì vậy $\widehat{IOQ} = \widehat{IKQ}$ $(1)$.

Tương tự, $OIPL$ cũng là tứ giác nội tiếp, vì vậy $\widehat{IOP} = \widehat{ILP}$ $(2)$.

Nhưng ta lại có $\triangle CIB \sim \triangle AID$ và từ $OK \perp CB$, $OL \perp AD$ cho nên $K$ và $L$ lần lượt là trung điểm của các dây cung $CB$ và $AD$, cho nên $\triangle CIK \sim \triangle AIL \Rightarrow \widehat{IKQ} = \widehat{ILP}$ $(3)$.

Từ $(1), (2)$ và $(3)$ ta có $\widehat{QOI} = \widehat{POI}$, hay $OI$ là phân giác $\widehat{QOP}$, mà $OI \perp PQ$ cho nên $IP = IQ$ (đ.p.c.m).

---

Tôi có thể phát biểu bài toán 1 dưới dạng sau:

> *Cho tứ giác $ADBC$ nội tiếp đường tròn tâm $O$; gọi $I$ là giao điểm hai đường chéo $CD$ và $AB$, $MN$ là một đường thẳng vuông góc với $OI$ tại $I$; $P$ và $Q$ lần lượt là giao điểm của hai cạnh đối diện $AD$ và $CB$ với $MN$. Chứng minh $IP = IQ$.*

Các bạn chú ý nội dung bài toán trên so với bài toán 1 không có gì thay đổi. Nhưng tôi nghĩ ta có thể đổi vai trò hai đường chéo thành hai cạnh đối diện còn hai cạnh đối diện thành hai đường chéo. Tôi có bài toán sau:

### Bài toán 2

Cho tứ giác $ABCD$ nội tiếp đường tròn tâm $O$; gọi $I$ là giao điểm của hai cạnh đối diện $AD$ và $BC$ kéo dài (điều kiện $AB \ne CD$). Qua $I$ ta dựng đường thẳng $d$ vuông góc với $OI$; đường thẳng này cắt hai đường chéo $AC$ và $BD$ kéo dài tại $M$ và $N$. Chứng minh $IM = IN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/216/figures/fig-08-con-buom-h2.svg' | relative_url }}" alt="Hình 2 — Bài toán 2">
  <figcaption>Hình 2</figcaption>
</figure>

**Giải.** Nối $OM$ với $ON$. Từ $O$ hạ $OH \perp BD$ và $OK \perp AC$. Xét tứ giác $IHON$ có $I$ và $H$ cùng nhìn $ON$ với một góc vuông cho nên tứ giác đó nội tiếp, vậy ta có $\widehat{IHN} = \widehat{ION}$ $(1)$.

Tương tự ta cũng có tứ giác $IKOM$ nội tiếp $\Rightarrow \widehat{IKM} = \widehat{IOM}$ $(2)$.

Ta lại có $\triangle IBD$ và $\triangle IAC$ có góc $I$ chung và $\widehat{B} = \widehat{A}$ (góc nội tiếp cùng chắn cung $\overset{\frown}{DC}$) cho nên $\triangle IBD \sim \triangle IAC$. Mà $OH \perp BD$ và $OK \perp AC \Rightarrow H$ và $K$ là trung điểm của các cạnh $BD$ và $AC$, cho nên $\triangle IHD \sim \triangle IKC \Rightarrow \widehat{IHN} = \widehat{IKM}$ $(3)$.

Từ $(1), (2)$ và $(3) \Rightarrow \widehat{ION} = \widehat{IOM}$, mà $OI \perp MN \Rightarrow IM = IN$ (đ.p.c.m).

---

Nếu trong bài toán 2 tôi thay hai đường chéo $BD$ và $AC$ bởi hai cạnh đối diện còn lại là $DC$ và $AB$, tôi có bài toán 3.

### Bài toán 3

Cho tứ giác $ABCD$ nội tiếp đường tròn tâm $O$; gọi $I$ là giao điểm hai cạnh đối diện $AD$ và $BC$ kéo dài; qua $I$ dựng đường thẳng $d$ vuông góc với $OI$. Cạnh $DC$ và $AB$ kéo dài lần lượt cắt $d$ tại $M$ và $N$. Chứng minh $IM = IN$.

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/216/figures/fig-09-con-buom-h3.svg' | relative_url }}" alt="Hình 3 — Bài toán 3">
  <figcaption>Hình 3</figcaption>
</figure>

**Giải.** Nối $OM$ và $ON$. Từ $O$ hạ $OH \perp DC$, ta có tứ giác $IHOM$ nội tiếp được đường tròn $\Rightarrow \widehat{IOM} = \widehat{IHM}$ $(1)$.

Từ $O$ hạ $OK \perp AB$, ta cũng có tứ giác $IOKN$ nội tiếp được đường tròn $\Rightarrow \widehat{ION} = \widehat{IKN}$ $(2)$.

Ta cũng chú ý $\triangle IDC \sim \triangle IBA$ và $H, K$ là các trung điểm của $DC$ và $AB$ cho nên $\triangle IHC \sim \triangle IKA \Rightarrow \widehat{IKA} = \widehat{IHC}$, hay $\widehat{IKN} = \widehat{IHM}$ $(3)$.

Từ $(1), (2)$ và $(3) \Rightarrow \widehat{IOM} = \widehat{ION}$, mà $OI \perp MN \Rightarrow IM = IN$ (đ.p.c.m).

*Lưu ý:* Ở bài toán 3 có thể xảy ra $DC \parallel AB$; lúc đó các bạn có thể xem hai điểm $M, N$ ở xa vô tận về hai phía (vì $DC \parallel AB \parallel d$), như vậy thì $I$ là trung điểm của $MN$ vẫn đúng.

---

Từ bài toán 1, 2, 3 ta rút ra bài toán tổng quát:

### Bài toán 4

Cho đường tròn tâm $O$; $d$ là một đường thẳng bất kì (không phải là tiếp tuyến của $(O)$); gọi $I$ là chân đường vuông góc hạ từ tâm $O$ tới $d$. Qua $I$ ta kẻ hai cát tuyến $IAB$ và $ICD$ tới đường tròn. Gọi $M, N$ lần lượt là giao điểm của $AC$ và $BD$ với $d$, và $P, Q$ lần lượt là giao điểm của $AD$ và $BC$ với $d$. Khi đó ta có: $I$ là trung điểm của $MN$ và $PQ$.

Nó tổng quát hơn bài toán 1 là $d$ có thể không cắt đường tròn $(O)$, và nếu $d$ cắt $(O)$ thì đó là bài toán 1.

Nếu ta đặc biệt hóa $A \equiv B$ thì khi đó cát tuyến $IAB$ suy biến về tiếp tuyến, ta có bài toán sau:

### Bài toán 5

Cho đường tròn tâm $O$, $d$ là một đường thẳng ở ngoài đường tròn $(O)$. Từ $O$ hạ $OI \perp d$. Qua $I$ ta kẻ tiếp tuyến $IA$ và cát tuyến $ICD$; gọi $M, N$ lần lượt là giao điểm của $d$ với các đường thẳng $AD$ và $AC$. Chứng minh $IM = IN$.

Đương nhiên nếu $ICD$ suy biến về là tiếp tuyến $IC$ thì bạn có ngay $AC \parallel d$ là một điều mà ta đã biết.

Đặc biệt ở bài toán 5, nếu $ICD$ là đường kính, bạn thu được bài toán 6:

### Bài toán 6

Cho đường tròn tâm $O$, $d$ là đường thẳng không cắt $(O)$, đường kính $DC \perp d$ tại $I$. Qua $I$ dựng tiếp tuyến $IA$ tới đường tròn; dây cung $DA$ cắt $d$ tại $M$. Khi đó ta có $IA = IM$.

Bài toán 5 và bài toán 6 xin dành lại để các bạn kiểm tra.
