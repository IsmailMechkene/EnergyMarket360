package com.example.course2.Repository;

import org.springframework.stereotype.Repository;
import com.example.course2.model.Content;
import com.example.course2.model.Status;
import com.example.course2.model.Type;

import jakarta.annotation.PostConstruct;

import java.time.LocalDateTime;
import java.util.ArrayList;
import java.util.List;
import java.util.Optional;

@Repository
public class ContentCollectionRepository {

    private final List<Content> contentList = new ArrayList<>();

    public ContentCollectionRepository() {}

    public List<Content> findAll() {
        return contentList;
    }

    public Optional<Content> findById(Integer id) {
        return contentList.stream().filter(c -> c.id().equals(id)).findFirst();
    }

    public void save(Content content) {
        this.contentList.add(content);
    }

    @PostConstruct
    private void init() {
        Content c = new Content(
            1, 
            "First Blog",
            "My first blog post",
            Status.IDEA,
            Type.ARTICLE,
            LocalDateTime.now(),
            null,
            "" );

        contentList.add(c);
    }

}
