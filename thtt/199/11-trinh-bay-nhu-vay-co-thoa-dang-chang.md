---
layout: thtt_article
title: "Trình bày như vậy có thỏa đáng chăng?"
slug: "11-trinh-bay-nhu-vay-co-thoa-dang-chang"
section: "Ống kính cải cách dạy và học toán"
author: "Đặng Kỳ Phong"
issue: 199
month: "1"
year: 1994
magazine_pages: "16"
pages: "16"
lang: vi
permalink: /thtt/199/11-trinh-bay-nhu-vay-co-thoa-dang-chang/
---

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/199/photos/ong-kinh-cai-cach.webp' | relative_url }}" alt="Chuyên mục Ống kính cải cách dạy và học toán">
</figure>

Trong SGK Hình học 10 – 1990 (đồng tác giả Nguyễn Gia Cốc – Trịnh Thế Vinh) trang 49 có nêu định lí:

> "Cho hai điểm bất kì $A$ và $M$:
> a) Nếu $A', M'$ lần lượt là ảnh của hai điểm $A, M$ trong một phép tịnh tiến thì $\overrightarrow{AM} = \overrightarrow{A'M'}$.
> b) Đảo lại, phép biến hình biến hai điểm $A, M$ thành hai điểm $A', M'$ sao cho $\overrightarrow{AM} = \overrightarrow{A'M'}$ là một phép tịnh tiến."

Cách diễn đạt như trên là chưa rành mạch. Thật vậy, vì $A, M$ là hai điểm đã cho nên xác định. Như vậy, để thỏa mãn điều kiện nêu trong phần b) chỉ cần chọn hai điểm $A', M'$ nào đó là có thể kết luận $F$ là một phép tịnh tiến. Để bác bỏ điều này, ta xét phản ví dụ sau đây: *"Cho hình chữ nhật $ABCD$. Xác định phép biến hình biến $A$ thành $D$, biến $B$ thành $C$ hay $\overrightarrow{DC} = \overrightarrow{AB}$."*

<figure class="thtt-fig">
  <img src="{{ '/public/thtt/199/figures/fig-14-ong-kinh-tinh-tien.svg' | relative_url }}" alt="Hình chữ nhật ABCD với giao điểm I và đường trung trực xy của AD">
  <figcaption>Phản ví dụ với phép đối xứng trục $xy$</figcaption>
</figure>

Gọi giao điểm của $AC, BD$ là $I$. Qua $I$ kẻ trung trực $xy$ của $AD$. Gọi $F$ là phép đối xứng trục $xy$, ta có $F : A \to D;\; B \to C$ hay $\overrightarrow{DC} = \overrightarrow{AB}$. Áp dụng phần b) định lí trên, ta có $F$ là một phép tịnh tiến $(1)$. Nhưng ta cũng có $F : A \to D;\; C \to B$ nhưng $\overrightarrow{AC} \ne \overrightarrow{DB}$ (vì cắt nhau tại $I$) nên áp dụng phần a) định lí trên, ta có $F$ không phải là một phép tịnh tiến, mâu thuẫn với $(1)$ (!).

Sau đây là một gợi ý về cách trình bày khác:

**Định lí:** Cho hai điểm bất kì $A$ và $A'$.
- a) Với mọi cặp điểm $M, M'$, nếu $A', M'$ theo thứ tự là ảnh của $A, M$ trong một phép tịnh tiến thì $\overrightarrow{A'M'} = \overrightarrow{AM}$.
- b) Đảo lại, phép biến hình $F$ biến điểm $A$ thành điểm $A'$ và mỗi điểm $M$ thành một điểm $M'$ tương ứng sao cho $\overrightarrow{A'M'} = \overrightarrow{AM}$ là một phép tịnh tiến.

**Chứng minh:**
- a) *(Bạn đọc tự tiến hành).*
- b) Vì cặp điểm $A, A'$ đã cho, ảnh $A'$ của $A$ trong phép biến hình là duy nhất nên vectơ $\overrightarrow{AA'}$ là một vectơ xác định. Hơn nữa, mỗi điểm $M$ trên mặt phẳng đều có ảnh $M'$ tương ứng sao cho $\overrightarrow{MM'} = \overrightarrow{AA'}$ (do $\overrightarrow{A'M'} = \overrightarrow{AM}$), nên theo định nghĩa phép tịnh tiến, ta có $F = T_{\vec{v}}$ với $\vec{v} = \overrightarrow{AA'}$ (đpcm).
