-- =========================================================================
-- Phobia Analyzer — Cloud PostgreSQL Database Schema
-- Run this script inside your Supabase SQL Editor to initialize all tables
-- and set up secure Row-Level Security (RLS) policies!
-- =========================================================================

-- Enable UUID extension if not enabled
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- 1. PROFILES TABLE (Syncs with Supabase auth.users)
CREATE TABLE IF NOT EXISTS public.profiles (
    id UUID REFERENCES auth.users ON DELETE CASCADE PRIMARY KEY,
    email TEXT UNIQUE NOT NULL,
    display_name TEXT,
    avatar_url TEXT,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT timezone('utc'::text, now())
);

-- Enable RLS for profiles
ALTER TABLE public.profiles ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Allow public read access to profiles" 
    ON public.profiles FOR SELECT 
    USING (true);

CREATE POLICY "Allow users to update their own profile" 
    ON public.profiles FOR UPDATE 
    USING (auth.uid() = id);

CREATE POLICY "Allow users to insert their own profile" 
    ON public.profiles FOR INSERT 
    WITH CHECK (auth.uid() = id);


-- 2. CHECK-INS TABLE (Anxiety ratings log)
CREATE TABLE IF NOT EXISTS public.checkins (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    user_id UUID REFERENCES auth.users ON DELETE CASCADE NOT NULL,
    date DATE NOT NULL DEFAULT CURRENT_DATE,
    rating INTEGER CHECK (rating >= 1 AND rating <= 10) NOT NULL,
    note TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT timezone('utc'::text, now())
);

-- Enable RLS for checkins
ALTER TABLE public.checkins ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Allow users to view their own checkins" 
    ON public.checkins FOR SELECT 
    USING (auth.uid() = user_id);

CREATE POLICY "Allow users to insert their own checkins" 
    ON public.checkins FOR INSERT 
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Allow users to update their own checkins" 
    ON public.checkins FOR UPDATE 
    USING (auth.uid() = user_id);

CREATE POLICY "Allow users to delete their own checkins" 
    ON public.checkins FOR DELETE 
    USING (auth.uid() = user_id);


-- 3. JOURNALS TABLE (Deep anxiety & trigger journal)
CREATE TABLE IF NOT EXISTS public.journals (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    user_id UUID REFERENCES auth.users ON DELETE CASCADE NOT NULL,
    date DATE NOT NULL DEFAULT CURRENT_DATE,
    text TEXT NOT NULL,
    score INTEGER CHECK (score >= 1 AND score <= 10),
    triggers TEXT[],
    summary TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT timezone('utc'::text, now())
);

-- Enable RLS for journals
ALTER TABLE public.journals ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Allow users to view their own journals" 
    ON public.journals FOR SELECT 
    USING (auth.uid() = user_id);

CREATE POLICY "Allow users to insert their own journals" 
    ON public.journals FOR INSERT 
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Allow users to update their own journals" 
    ON public.journals FOR UPDATE 
    USING (auth.uid() = user_id);

CREATE POLICY "Allow users to delete their own journals" 
    ON public.journals FOR DELETE 
    USING (auth.uid() = user_id);


-- 4. QUIZ HISTORY TABLE (DSM-5 self-assessments)
CREATE TABLE IF NOT EXISTS public.quiz_history (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    user_id UUID REFERENCES auth.users ON DELETE CASCADE NOT NULL,
    date DATE NOT NULL DEFAULT CURRENT_DATE,
    score INTEGER NOT NULL,
    answers JSONB,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT timezone('utc'::text, now())
);

-- Enable RLS for quiz_history
ALTER TABLE public.quiz_history ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Allow users to view their own quiz history" 
    ON public.quiz_history FOR SELECT 
    USING (auth.uid() = user_id);

CREATE POLICY "Allow users to insert their own quiz history" 
    ON public.quiz_history FOR INSERT 
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Allow users to delete their own quiz history" 
    ON public.quiz_history FOR DELETE 
    USING (auth.uid() = user_id);


-- 5. AI CHAT HISTORY TABLE (Conversational logs)
CREATE TABLE IF NOT EXISTS public.chat_history (
    user_id UUID REFERENCES auth.users ON DELETE CASCADE PRIMARY KEY,
    messages JSONB NOT NULL,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT timezone('utc'::text, now())
);

-- Enable RLS for chat_history
ALTER TABLE public.chat_history ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Allow users to view their own chat history" 
    ON public.chat_history FOR SELECT 
    USING (auth.uid() = user_id);

CREATE POLICY "Allow users to insert their own chat history" 
    ON public.chat_history FOR INSERT 
    WITH CHECK (auth.uid() = user_id);

CREATE POLICY "Allow users to update their own chat history" 
    ON public.chat_history FOR UPDATE 
    USING (auth.uid() = user_id);


-- 6. FEEDBACK TABLE (User suggestions & ratings)
CREATE TABLE IF NOT EXISTS public.feedback (
    id UUID DEFAULT gen_random_uuid() PRIMARY KEY,
    user_id UUID REFERENCES auth.users ON DELETE SET NULL,
    user_email TEXT,
    category TEXT NOT NULL,
    rating INTEGER CHECK (rating >= 1 AND rating <= 5) NOT NULL,
    comments TEXT NOT NULL,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT timezone('utc'::text, now())
);

-- Enable RLS for feedback
ALTER TABLE public.feedback ENABLE ROW LEVEL SECURITY;

CREATE POLICY "Allow public insert to feedback" 
    ON public.feedback FOR INSERT 
    WITH CHECK (true);

CREATE POLICY "Allow users to view their own feedback" 
    ON public.feedback FOR SELECT 
    USING (auth.uid() = user_id OR user_id IS NULL);

-- =========================================================================
-- AUTOMATIC PROFILE TRIGGER DEFINITION
-- This automatically inserts a record into public.profiles whenever a 
-- user registers through Supabase Auth (e.g. Google OAuth Sign-In).
-- =========================================================================
CREATE OR REPLACE FUNCTION public.handle_new_user()
RETURNS TRIGGER AS $$
BEGIN
    INSERT INTO public.profiles (id, email, display_name, avatar_url)
    VALUES (
        new.id,
        new.email,
        COALESCE(new.raw_user_meta_data->>'full_name', new.raw_user_meta_data->>'display_name', new.email),
        COALESCE(new.raw_user_meta_data->>'avatar_url', '')
    )
    ON CONFLICT (id) DO UPDATE
    SET email = EXCLUDED.email,
        display_name = EXCLUDED.display_name,
        avatar_url = EXCLUDED.avatar_url,
        updated_at = timezone('utc'::text, now());
    RETURN new;
END;
$$ LANGUAGE plpgsql SECURITY DEFINER;

-- Drop trigger if exists
DROP TRIGGER IF EXISTS on_auth_user_created ON auth.users;

-- Create the trigger
CREATE TRIGGER on_auth_user_created
    AFTER INSERT ON auth.users
    FOR EACH ROW EXECUTE FUNCTION public.handle_new_user();
